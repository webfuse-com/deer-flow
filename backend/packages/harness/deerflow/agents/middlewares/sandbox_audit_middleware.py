"""SandboxAuditMiddleware - bash command security auditing."""

import ipaddress
import json
import logging
import os
import re
import shlex
from collections.abc import Awaitable, Callable
from datetime import UTC, datetime
from typing import override

from langchain.agents.middleware import AgentMiddleware
from langchain_core.messages import ToolMessage
from langgraph.prebuilt.tool_node import ToolCallRequest
from langgraph.types import Command

from deerflow.agents.thread_state import ThreadState
from deerflow.sandbox.command_classify import split_compound_command as _split_compound_command  # [argus patch #81]

logger = logging.getLogger(__name__)

# ---------------------------------------------------------------------------
# Command classification rules
# ---------------------------------------------------------------------------

# Executables whose output is dangerous to *execute*. Used by the command
# substitution rules below; ``\b`` prevents matching unrelated names that merely
# start with one of these words (``shellcheck``, ``shasum``, ``pythonic-tool``).
_RISKY_SUBSTITUTION_EXECUTABLES = r"(?:curl|wget|bash|sh|python[\d.]*|ruby|perl|base64)\b"

# A substitution opening one of those executables, in any of its spellings:
# ``$(cmd``, ``<(cmd``, or the backtick form, which has no parenthesis. Sharing
# one opener is what keeps ``eval `curl u` `` from slipping past a rule written
# only for ``eval $(curl u)``.
_RISKY_SUBSTITUTION = rf"(?:[$<]\(\s*|`\s*){_RISKY_SUBSTITUTION_EXECUTABLES}"

# Interpreters that execute a *code string* handed to them as an argument, and
# the flags that receive it: ``-c`` (shells, python), ``-e`` (perl/ruby/node),
# ``-p`` (perl/node print loop), ``-r`` (php). Whatever the flag receives is
# executed, so a risky substitution there is executed too -- the same class as
# ``eval``/``source``, spelled with a flag instead. A here-string (``<<<``)
# reaches the same place through stdin.
#
# These are position-blind on purpose: ``bash -c`` is an execution context
# wherever it appears, including as an argument to something else
# (``xargs sh -c "$(curl url)"``). The leading-flag repetition is bounded so the
# alternation cannot backtrack on long input.
_CODE_STRING_INTERPRETERS = r"(?:(?:ba|da|k|z)?sh|python[\d.]*|perl|ruby|node|php)"
_LEADING_FLAGS = r"(?:-\w+\s+){0,4}"
# Flags before a stdin redirect or program operand also include the bare `-`
# ("read the program from stdin") and long forms. A flag taking its value as the
# next word (`-o pipefail`, `--rcfile f`) can hide either form; its value is
# indistinguishable from a script argument in this heuristic (a documented gap).
_STDIN_SCRIPT_FLAGS = r"(?:--?[-\w]*\s+){0,4}"

# A command position is not always the first character: POSIX shell allows leading
# variable assignments, and exec wrappers keep what follows in command position
# (``FOO=1 $(curl url)``, ``env FOO=1 $(curl url)``, ``nohup $(curl url)``). The
# assignment branch cannot match ``x=$(curl url)`` because it requires whitespace
# between the assignment and the substitution, so value position stays allowed.
# The repetition is bounded to keep the alternation from backtracking on long input.
_COMMAND_POSITION_PREFIX = r"(?:(?:env|command|builtin|exec|nohup|time|sudo|doas)\s+|\w+=\S*\s+){0,8}"

# Each pattern is compiled once at import time. They run on the event loop for
# every bash call, over commands of up to 10,000 characters. A rule that scans to
# the end of the command again from every character of a long run (`>>>>`,
# `rm -rrrr`, repeated `base64 -d`) holds the loop for seconds at that length.
# The comments on those rules say how each one avoids that.
_HIGH_RISK_PATTERNS: list[re.Pattern[str]] = [
    # --- original rules (retained) ---
    # The flag word is one token that contains an `r`. The lookahead finds the
    # `r` once instead of trying every split of a long token around one.
    re.compile(r"rm\s+-(?=\S*r)\S*+\s+(/\*?|~/?\*?|/home\b|/root\b)\s*$"),
    re.compile(r"dd\s+if="),
    re.compile(r"mkfs"),
    re.compile(r"cat\s+/etc/shadow"),
    # A redirect target is tried from the first `>` of a run only; every later
    # `>` of the run would reach the same target.
    re.compile(r"(?<!>)>+\s*/etc/"),
    # --- pipe to sh/bash (generalised, replaces old curl|sh rule) ---
    re.compile(r"\|\s*(ba)?sh\b"),
    # --- eval/source execute a substitution regardless of its position. The `.`
    # spelling is deliberately *not* here: as a path argument (`du -sh . $(curl u)`)
    # a dot is value position, so it is matched in command position only, below. ---
    re.compile(rf"\b(?:eval|source)\s+[\"']?{_RISKY_SUBSTITUTION}"),
    # `eval . $(curl u)` executes the same fetched content one step removed:
    # eval re-parses the dot builtin, which sources the substitution's output.
    # `_COMMAND_POSITION_PREFIX` still admits wrappers (`eval env . $(curl u)`).
    re.compile(rf"\b(?:eval|source)\s+{_COMMAND_POSITION_PREFIX}\.\s+[\"']?{_RISKY_SUBSTITUTION}"),
    # --- an interpreter's code-string flag is an execution context too ---
    re.compile(rf"\b{_CODE_STRING_INTERPRETERS}\s+{_LEADING_FLAGS}-[cepr]\s+[\"']?{_RISKY_SUBSTITUTION}"),
    re.compile(rf"\b{_CODE_STRING_INTERPRETERS}\s+{_LEADING_FLAGS}<<<\s*[\"']?{_RISKY_SUBSTITUTION}"),
    # --- base64 decode piped to execution: `base64`, whitespace, then `-d` and a
    # later `|` on the line where that whitespace ends. The first `base64` of a
    # line leaves the most of that line to search, so it is the only one tried
    # from the line start; the second branch takes a `base64` whose whitespace
    # crosses a newline. The atomic groups keep the first `-d` and the first `|`
    # after it, so a failed line is not searched again. ---
    re.compile(r"(?m)^(?>[^\n]*?base64\s++)(?>.*?-d)(?>.*?\|)|base64[^\S\n]*+\n\s*+(?>.*?-d)(?>.*?\|)"),
    # --- overwrite system binaries ---
    re.compile(r"(?<!>)>+\s*(/usr/bin/|/bin/|/sbin/)"),
    # --- overwrite shell startup files ---
    re.compile(r"(?<!>)>+\s*~/?\.(bashrc|profile|zshrc|bash_profile)"),
    # --- process environment leakage ---
    re.compile(r"/proc/[^/]+/environ"),
    # --- dynamic linker hijack (one-step escalation) ---
    re.compile(r"\b(LD_PRELOAD|LD_LIBRARY_PATH)\s*="),
    # --- bash built-in networking (bypasses tool allowlists) ---
    re.compile(r"/dev/tcp/"),
    # --- fork bomb: fn(){ ... | fn & } (the function name must recur after the
    # pipe; kept byte-identical to _FORK_BOMB_PATTERN in skills/skillscan/orchestrator.py) ---
    re.compile(r"(?P<fn>[^\s(){};|&]{1,64})\(\)\s*\{[^{}]{0,2048}\|\s*[^{}\s&]{0,64}(?P=fn)\s*&"),  # :(){ :|:& };:
    re.compile(r"while\s+true.*&\s*done"),  # while true; do bash & done
]

# Command substitution in *command position*: the substitution result becomes the
# command that runs, so fetched or interpreted content is executed.
#
# These are matched anchored against a single sub-command, never against the whole
# compound string, because position is what distinguishes the two shapes:
#
#   $(curl url)          → executes what was downloaded          → block
#   x=$(curl url)        → captures the output into a variable   → pass
#   echo $(curl url)     → passes the output as an argument      → pass
#
# The previous unanchored rule could not tell them apart and refused everyday
# output capture (issue #4611).
_HIGH_RISK_COMMAND_POSITION_PATTERNS: list[re.Pattern[str]] = [
    re.compile(rf"^{_COMMAND_POSITION_PREFIX}[\"']?\$\(\s*{_RISKY_SUBSTITUTION_EXECUTABLES}"),
    re.compile(rf"^{_COMMAND_POSITION_PREFIX}[\"']?`\s*{_RISKY_SUBSTITUTION_EXECUTABLES}"),
    # `.` is the POSIX spelling of `source` and executes the substitution it is
    # handed. Anchoring keeps it in command position: a dot that is an ordinary
    # path argument (`du -sh . $(curl u)`) stays value position.
    re.compile(rf"^{_COMMAND_POSITION_PREFIX}\.\s+[\"']?{_RISKY_SUBSTITUTION}"),
]

# `cmd < <(curl u)` is only an execution when *nothing* else supplies the
# program: a script operand (`bash < <(curl u) consumer.sh`) or a noexec flag
# (`bash -n < <(curl u)`) keeps the fetched bytes as data, and `.`/`source`
# require a filename, so they never read a program from stdin at all. That is
# more than one anchored pattern can express, so it is decided from the token
# list instead.
_STDIN_SUBSTITUTION_RE = re.compile(rf"<\s*<\s*\(\s*{_RISKY_SUBSTITUTION_EXECUTABLES}[^)]*\)")
_STDIN_TRAILING_OPERATOR_RE = re.compile(r"^\s*(?:$|[|;&<>)(])")
_SHELL_NOEXEC_RE = re.compile(r"(?:^|\s)(?:-n|--noexec)(?=\s|$)")
_SHELL_INTERPRETER_RE = re.compile(r"^(?:ba|da|k|z)?sh$")
_STDIN_INTERPRETER_HEAD_RE = re.compile(rf"^{_COMMAND_POSITION_PREFIX}({_CODE_STRING_INTERPRETERS})\s+({_STDIN_SCRIPT_FLAGS})(?=<\s*<\s*\()")

# An interpreter handed a process substitution as its *operand* (`bash <(curl u)`)
# runs the fetched bytes as the program; the substitution is a filename, not a
# redirect. A script operand in front (`bash script.sh <(curl u)`) keeps it an
# ordinary argument, and a noexec shell (`bash -n <(curl u)`) only parses it.
_PROCESS_SUBSTITUTION_RE = re.compile(rf"<\s*\(\s*{_RISKY_SUBSTITUTION_EXECUTABLES}[^)]*\)")
_PROCESS_SUBSTITUTION_PROGRAM_RE = re.compile(rf"^{_COMMAND_POSITION_PREFIX}({_CODE_STRING_INTERPRETERS})\s+({_STDIN_SCRIPT_FLAGS})(?=<\s*\()")


def _stdin_program_substitution(command: str) -> bool:
    """Return True when *command* feeds a fetched program to an interpreter on stdin.

    The interpreter must be in command position, the process substitution must be
    its stdin redirect, there must be no script operand after the redirect, and a
    shell must not be in noexec mode.
    """
    head = _STDIN_INTERPRETER_HEAD_RE.match(command)
    if head is None:
        return False
    interpreter, flags = head.group(1), head.group(2)
    if _SHELL_INTERPRETER_RE.match(interpreter) and _SHELL_NOEXEC_RE.search(flags):
        return False
    rest = command[head.end() :]
    substitution = _STDIN_SUBSTITUTION_RE.match(rest)
    if substitution is None:
        return False
    return bool(_STDIN_TRAILING_OPERATOR_RE.match(rest[substitution.end() :]))


def _process_substitution_program(command: str) -> bool:
    """Return True when *command* hands a fetched process substitution to an interpreter as its program.

    The interpreter must be in command position and the substitution its first
    operand: a script operand in front keeps it an argument, and a shell in
    noexec mode only parses it.
    """
    head = _PROCESS_SUBSTITUTION_PROGRAM_RE.match(command)
    if head is None:
        return False
    if _SHELL_INTERPRETER_RE.match(head.group(1)) and _SHELL_NOEXEC_RE.search(head.group(2)):
        return False
    return bool(_PROCESS_SUBSTITUTION_RE.match(command[head.end() :]))


_MEDIUM_RISK_PATTERNS: list[re.Pattern[str]] = [
    re.compile(r"chmod\s+777"),
    re.compile(r"pip3?\s+install"),
    re.compile(r"apt(-get)?\s+install"),
    # sudo/su: no-op under Docker root; warn so LLM is aware
    re.compile(r"\b(sudo|su)\b"),
    # PATH modification: long attack chain, warn rather than block
    re.compile(r"\bPATH\s*="),
]

# Shell exit markers at the end of the output (mirrors
# ``sandbox.tools._BASH_EXIT_MARKER_TAIL_RE``, plus a bare ``Exit Code: N``):
# local ``Exit Code: N`` and remote ``Command exited with code N``. Remote
# providers emit the latter as the whole output; it is matched after other
# output too, so the warning never lands after either form.
_EXIT_MARKER_TAIL_RE = re.compile(r"(?:(?:^|\n)Exit Code: -?\d+|\n?Command exited with code -?\d+)\s*$")
_SILENT_EXIT_MARKER_RE = re.compile(r"Command exited with code -?\d+")


# [argus patch #158] Network clients aimed at an internal address. On Argus a
# sandbox sits on its own Podman network; other containers live in 10.89.0.0/16
# and the host's tailnet in 100.64.0.0/10, and the sandbox egress guard drops
# every packet the sandbox sends there. A client pointed at such a literal can
# only hang until its own timeout (curl has none), so the shell call stalls and
# the sandbox is recycled as an uncertain outcome. 2026-10-24 (atlas-salome,
# Cerberus 11867): the agent read an access-log line
# ``10.89.0.43:33306 - "GET /lexis/people/jeroen"`` and curled the CLIENT's
# address and source port as if it were the service. Refusing up front gives
# the agent a reason it can act on instead of a hang. Hostnames are never
# refused: ``argus-<stack>-nginx:4000`` is the sandbox's own model gate.
_NETWORK_CLIENTS = frozenset({"curl", "wget", "nc", "ncat", "netcat", "telnet", "ssh", "http", "https"})
_INTERNAL_NETWORKS = (
    (ipaddress.IPv4Network("10.89.0.0/16"), "the internal container network (10.89.0.0/16)"),
    (ipaddress.IPv4Network("100.64.0.0/10"), "the host's tailnet (100.64.0.0/10)"),
)
# Words that run the rest of the line as the command (``timeout`` also takes a duration).
_CLIENT_WRAPPERS = frozenset({"env", "sudo", "doas", "command", "exec", "nohup", "time", "timeout", "nice", "stdbuf", "xargs"})
_IPV4_LITERAL_RE = re.compile(r"(?<![\w.])(\d{1,3}(?:\.\d{1,3}){3})(?![\w.])")
# ``x=$(``, ``$(``, a backtick or ``(`` opening a token: the word after it runs.
_SUBSTITUTION_OPENER_RE = re.compile(r"^(?:\w+=)?(?:\$\(|`|\()+")


def _internal_address(token: str) -> tuple[str, str] | None:
    for literal in _IPV4_LITERAL_RE.findall(token):
        try:
            address = ipaddress.IPv4Address(literal)
        except ValueError:
            continue
        for network, label in _INTERNAL_NETWORKS:
            if address in network:
                return literal, label
    return None


def _client_words(tokens: list[str]) -> list[int]:
    """Indexes of tokens that run as a command: the command word (after
    assignments and wrappers) and any word a substitution opens."""
    found: list[int] = []
    in_command = False
    skip_value = False
    for index, token in enumerate(tokens):
        opener = _SUBSTITUTION_OPENER_RE.match(token)
        word = token[opener.end() :] if opener else token
        if opener and word:
            found.append(index)
            continue
        if in_command:
            continue
        if skip_value:
            skip_value = False
            continue
        if re.fullmatch(r"\w+=\S*", word) or (found and word.startswith("-")):
            continue
        base = os.path.basename(word)
        if base in _CLIENT_WRAPPERS:
            skip_value = base == "timeout"
            found.append(-1)  # marks "a wrapper was seen" so its flags are skipped
            continue
        found.append(index)
        in_command = True
    return [i for i in found if i >= 0]


def _internal_network_target(command: str) -> tuple[str, str, str] | None:
    """(client, address, network label) when a network client in *command*
    targets an internal IPv4 literal, else None."""
    for sub in _split_compound_command(command, split_pipes=True):
        try:
            tokens = shlex.split(sub)
        except ValueError:
            tokens = sub.split()
        for index in _client_words(tokens):
            word = _SUBSTITUTION_OPENER_RE.sub("", tokens[index])
            client = os.path.basename(word)
            if client not in _NETWORK_CLIENTS:
                continue
            for token in tokens[index + 1 :]:
                hit = _internal_address(token)
                if hit:
                    return client, hit[0], hit[1]
    return None


def _matches_high_risk(candidate: str) -> bool:
    """Return True if *candidate* (one sub-command) matches any high-risk rule."""
    if any(pattern.search(candidate) for pattern in _HIGH_RISK_PATTERNS):
        return True
    # Anchored: only meaningful for a single sub-command, not a compound string.
    return any(pattern.match(candidate) for pattern in _HIGH_RISK_COMMAND_POSITION_PATTERNS)


def _classify_single_command(command: str) -> str:
    """Classify a single (non-compound) command. Return 'block', 'warn', or 'pass'."""
    normalized = " ".join(command.split())

    if _matches_high_risk(normalized):
        return "block"

    if _stdin_program_substitution(normalized):
        return "block"

    if _process_substitution_program(normalized):
        return "block"

    # Also try shlex-parsed tokens for high-risk detection
    try:
        tokens = shlex.split(command)
        joined = " ".join(tokens)
        if _matches_high_risk(joined):
            return "block"
    except ValueError:
        # Heredocs and other multiline shell forms may be valid bash but
        # unparseable by shlex. Raw high-risk patterns were already checked.
        pass

    for pattern in _MEDIUM_RISK_PATTERNS:
        if pattern.search(normalized):
            return "warn"

    return "pass"


def _classify_command(command: str) -> str:
    """Return 'block', 'warn', or 'pass'.

    Strategy:
    1. First scan the *whole* raw command against high-risk patterns. This
       catches structural attacks like ``while true; do bash & done`` or
       ``:(){ :|:& };:`` that span multiple shell statements — splitting them
       on ``;`` would destroy the pattern context.
    2. Then split compound commands (e.g. ``cmd1 && cmd2 ; cmd3``) and
       classify each sub-command independently. The most severe verdict wins.
    """
    # Pass 1: whole-command high-risk scan (catches multi-statement patterns)
    normalized = " ".join(command.split())
    for pattern in _HIGH_RISK_PATTERNS:
        if pattern.search(normalized):
            return "block"

    # Pass 2: per-sub-command classification. Pipes split here too, because the
    # word after a pipe starts a new command position (``echo hi | $(curl ...)``).
    sub_commands = _split_compound_command(command, split_pipes=True)
    worst = "pass"
    for sub in sub_commands:
        verdict = _classify_single_command(sub)
        if verdict == "block":
            return "block"  # short-circuit: can't get worse
        if verdict == "warn":
            worst = "warn"
    return worst


# ---------------------------------------------------------------------------
# Middleware
# ---------------------------------------------------------------------------


# --- Audit-log redaction (patch #84) -----------------------------------------
# Coarse on purpose: a masked non-secret costs a few characters of an audit
# line; an unmasked credential in the journal is an incident. Kinds:
#   known key prefixes (OpenAI/OpenRouter sk-, Webfuse ak_, GitHub gh*_/pat,
#   Slack xox*, AWS AKIA, Google AIza), JWTs, Telegram bot tokens, PEM blocks,
#   "Bearer <token>", user:password@ in URLs, and NAME = "value" assignments for
#   the names agents actually use (TOKEN, KEY, API_KEY, SECRET, PASSWORD, ...).
_REDACT_VALUE = r"[A-Za-z0-9_\-./+=~:]{8,}"
_REDACT_PATTERNS: list[tuple[str, re.Pattern[str], int]] = [
    ("key", re.compile(r"\bsk-(?:proj-|ant-|or-v1-)?[A-Za-z0-9_\-]{16,}"), 0),
    ("key", re.compile(r"\bak_[A-Za-z0-9_\-]{16,}"), 0),
    ("key", re.compile(r"\b(?:gh[pousr]_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,})"), 0),
    ("key", re.compile(r"\bxox[abprs]-[A-Za-z0-9\-]{10,}"), 0),
    ("key", re.compile(r"\bAKIA[0-9A-Z]{16}\b"), 0),
    ("key", re.compile(r"\bAIza[0-9A-Za-z_\-]{35}"), 0),
    ("jwt", re.compile(r"\beyJ[A-Za-z0-9_\-]{8,}\.[A-Za-z0-9_\-]{8,}\.[A-Za-z0-9_\-]{8,}"), 0),
    ("telegram", re.compile(r"\b\d{8,10}:[A-Za-z0-9_\-]{35}\b"), 0),
    ("pem", re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----.*?(?:-----END [A-Z ]*PRIVATE KEY-----|$)", re.S), 0),
    ("bearer", re.compile(r"(?i)\bbearer\s+" + _REDACT_VALUE), 0),
    ("url-password", re.compile(r"(?i)\b[a-z][a-z0-9+.\-]*://[^/\s:@]+:([^@\s/]{4,})@"), 1),
    (
        "assignment",
        re.compile(
            r"(?i)(?:^|(?<=[^A-Za-z0-9_]))(?:api[_\-]?key|apikey|access[_\-]?key|secret[_\-]?key|"
            r"client[_\-]?secret|private[_\-]?key|auth[_\-]?token|access[_\-]?token|refresh[_\-]?token|"
            r"session[_\-]?token|token|secret|passw(?:or)?d|authorization|x-api-key|key|cookie)\b"
            r"[\"']?\s*[=:]\s*[\"']?(" + _REDACT_VALUE + r")"
        ),
        1,
    ),
]
_REDACT_SKIP_VALUES = re.compile(
    r"(?i)^(?:expired|invalid|missing|required|none|null|true|false|redacted|failed|error|"
    r"unknown|expected|provided|not[_\-]?found|authentication|does[_\-]?not|<redacted)"
)


def _redact_secrets(text: str) -> str:
    """Replace credential-shaped spans with <redacted:KIND>; idempotent."""
    if not text:
        return text
    spans: list[tuple[int, int, str]] = []
    for kind, rx, grp in _REDACT_PATTERNS:
        for m in rx.finditer(text):
            value = m.group(grp)
            if value is None:
                continue
            if kind == "assignment" and (_REDACT_SKIP_VALUES.match(value) or value.isdigit()):
                continue
            spans.append((m.start(grp), m.end(grp), kind))
    if not spans:
        return text
    spans.sort(key=lambda s: (s[0], -s[1]))
    out: list[str] = []
    pos = 0
    for start, end, kind in spans:
        if start < pos:
            continue
        out.append(text[pos:start])
        out.append(f"<redacted:{kind}>")
        pos = end
    out.append(text[pos:])
    return "".join(out)


class SandboxAuditMiddleware(AgentMiddleware[ThreadState]):
    """Bash command security auditing middleware.

    For every ``bash`` tool call:
    1. **Command classification**: regex + shlex analysis grades commands as
       high-risk (block), medium-risk (warn), or safe (pass).
    2. **Audit log**: every bash call is recorded as a structured JSON entry
       via the standard logger (visible in gateway.log).

    High-risk commands (e.g. ``rm -rf /``, ``curl url | bash``) are blocked:
    the handler is not called and an error ``ToolMessage`` is returned so the
    agent loop can continue gracefully.

    Medium-risk commands (e.g. ``pip install``, ``chmod 777``) are executed
    normally; a warning is appended to the tool result so the LLM is aware.
    """

    state_schema = ThreadState

    # ------------------------------------------------------------------
    # Helpers
    # ------------------------------------------------------------------

    def _get_thread_id(self, request: ToolCallRequest) -> str | None:
        runtime = request.runtime  # ToolRuntime; may be None-like in tests
        if runtime is None:
            return None
        ctx = getattr(runtime, "context", None) or {}
        thread_id = ctx.get("thread_id") if isinstance(ctx, dict) else None
        if thread_id is None:
            cfg = getattr(runtime, "config", None) or {}
            thread_id = cfg.get("configurable", {}).get("thread_id")
        return thread_id

    _AUDIT_COMMAND_LIMIT = 200
    # Hard ceiling for any audited command. The audit line goes to the journal,
    # which is copied nightly into host-side dumps and read by Cerberus, so a
    # 4 KB heredoc logged verbatim is 4 KB of agent-authored text persisted on
    # the host per bash call.
    _AUDIT_COMMAND_HARD_LIMIT = 1000

    def _write_audit(self, thread_id: str | None, command: str, verdict: str, *, truncate: bool = False) -> None:
        # Redact BEFORE truncating so a secret is never kept just because it sat
        # inside the first N characters. Patch #84 (2026-08-27): agents write
        # heredocs with credentials inline (TOKEN = "...", KEY = "..."), and this
        # line put a live Recruitee token and a Webfuse session-mcp key into the
        # systemd journal, where anything reading logs could see them.
        audited_command = _redact_secrets(command)
        limit = self._AUDIT_COMMAND_LIMIT if truncate else self._AUDIT_COMMAND_HARD_LIMIT
        if len(audited_command) > limit:
            audited_command = f"{audited_command[:limit]}... ({len(command)} chars)"
        record = {
            "timestamp": datetime.now(UTC).isoformat(),
            "thread_id": thread_id or "unknown",
            "command": audited_command,
            "verdict": verdict,
        }
        logger.info("[SandboxAudit] %s", json.dumps(record, ensure_ascii=False))

    def _build_block_message(self, request: ToolCallRequest, reason: str) -> ToolMessage:
        tool_call_id = str(request.tool_call.get("id") or "missing_id")
        if reason == "command too long":
            # [argus patch #129] Name the limit and the way out. The generic
            # "safer alternative" left the model guessing: atlas-ashish
            # 605cfd06 generated a 6,203-token heredoc for 82 s, got this
            # message, and had to work out write_file on its own.
            raw = request.tool_call.get("args", {}).get("command")
            length = len(raw) if isinstance(raw, str) else 0
            return ToolMessage(
                content=(
                    f"Command blocked: command too long ({length:,} characters; the limit is {self._command_max_chars:,}). "
                    "Nothing ran. Write the script or data to a file with write_file, then run it with a short bash command "
                    "(for example: python3 /mnt/user-data/workspace/script.py)."
                ),
                tool_call_id=tool_call_id,
                name="bash",
                status="error",
            )
        if reason == "internal network address":
            # [argus patch #158] Say why it would fail and what works instead.
            raw = request.tool_call.get("args", {}).get("command")
            target = _internal_network_target(raw if isinstance(raw, str) else "")
            client, address, network = target or ("this client", "that address", "the internal network")
            return ToolMessage(
                content=(
                    f"Command blocked: {client} targets {address}, which is on {network}. Nothing ran. "
                    "This sandbox cannot reach other containers or the host there: the egress guard drops every "
                    "packet, so the call would only hang until it timed out. If you copied the address from a log "
                    "line, it is most likely the CLIENT's address and port, not the service's. To use a service, "
                    "call the tool or MCP server that fronts it; for models, use the model gate URL already in "
                    "your environment (a hostname, which is allowed)."
                ),
                tool_call_id=tool_call_id,
                name="bash",
                status="error",
            )
        return ToolMessage(
            content=f"Command blocked: {reason}. Please use a safer alternative approach.",
            tool_call_id=tool_call_id,
            name="bash",
            status="error",
        )

    def _append_warn_to_result(self, result: ToolMessage | Command, command: str) -> ToolMessage | Command:
        """Append a warning note to the tool result for medium-risk commands."""
        if not isinstance(result, ToolMessage):
            return result
        warning = f"\n\n⚠️ Warning: `{command}` is a medium-risk command that may modify the runtime environment."
        if isinstance(result.content, list):
            new_content = list(result.content) + [{"type": "text", "text": warning}]
        else:
            content = str(result.content)
            if _SILENT_EXIT_MARKER_RE.fullmatch(content.strip()):
                # The whole output IS the exit marker; evidence consumers
                # fullmatch it, so any added text would erase the failure.
                return result
            # Keep a trailing exit marker last: evidence consumers anchor on
            # it to recover the real shell status (see sandbox/tools.py).
            marker = _EXIT_MARKER_TAIL_RE.search(content)
            cut = marker.start() if marker else len(content)
            new_content = content[:cut] + warning + content[cut:]
        # model_copy keeps additional_kwargs (deerflow_tool_meta), artifact and id.
        return result.model_copy(update={"content": new_content})

    # ------------------------------------------------------------------
    # Input sanitisation
    # ------------------------------------------------------------------

    # Normal bash commands rarely exceed a few hundred characters.  10 000 is
    # well above any legitimate use case yet a tiny fraction of Linux ARG_MAX.
    # Anything longer is almost certainly a payload injection or base64-encoded
    # attack string.
    _MAX_COMMAND_LENGTH = 10_000

    def __init__(self, command_max_chars: int | None = None):
        """[argus] ``command_max_chars`` overrides the per-command length cap;
        ``None`` falls back to the upstream class default so a config-less
        ``SandboxAuditMiddleware()`` keeps its original behavior."""
        super().__init__()
        self._command_max_chars = command_max_chars if command_max_chars is not None else self._MAX_COMMAND_LENGTH

    def _validate_input(self, command: str) -> str | None:
        """Return ``None`` if *command* is acceptable, else a rejection reason."""
        if not command.strip():
            return "empty command"
        if len(command) > self._command_max_chars:
            return "command too long"
        if "\x00" in command:
            return "null byte detected"
        return None

    # ------------------------------------------------------------------
    # Core logic (shared between sync and async paths)
    # ------------------------------------------------------------------

    def _pre_process(self, request: ToolCallRequest) -> tuple[str, str | None, str, str | None]:
        """
        Returns (command, thread_id, verdict, reject_reason).
        verdict is 'block', 'warn', or 'pass'.
        reject_reason is non-None only for input sanitisation rejections.
        """
        args = request.tool_call.get("args", {})
        raw_command = args.get("command")
        command = raw_command if isinstance(raw_command, str) else ""
        thread_id = self._get_thread_id(request)

        # ① input sanitisation — reject malformed input before regex analysis
        reject_reason = self._validate_input(command)
        if reject_reason:
            self._write_audit(thread_id, command, "block", truncate=True)
            logger.warning("[SandboxAudit] INVALID INPUT thread=%s reason=%s", thread_id, reject_reason)
            return command, thread_id, "block", reject_reason

        # [argus patch #158] refuse a client aimed at an internal address
        if _internal_network_target(command):
            self._write_audit(thread_id, command, "block")
            logger.warning("[SandboxAudit] BLOCKED (internal address) thread=%s cmd=%r", thread_id, command)
            return command, thread_id, "block", "internal network address"

        # ② classify command
        verdict = _classify_command(command)

        # ③ audit log
        self._write_audit(thread_id, command, verdict)

        if verdict == "block":
            logger.warning("[SandboxAudit] BLOCKED thread=%s cmd=%r", thread_id, command)
        elif verdict == "warn":
            logger.warning("[SandboxAudit] WARN (medium-risk) thread=%s cmd=%r", thread_id, command)

        return command, thread_id, verdict, None

    # ------------------------------------------------------------------
    # wrap_tool_call hooks
    # ------------------------------------------------------------------

    @override
    def wrap_tool_call(
        self,
        request: ToolCallRequest,
        handler: Callable[[ToolCallRequest], ToolMessage | Command],
    ) -> ToolMessage | Command:
        if request.tool_call.get("name") != "bash":
            return handler(request)

        command, _, verdict, reject_reason = self._pre_process(request)
        if verdict == "block":
            reason = reject_reason or "security violation detected"
            return self._build_block_message(request, reason)
        result = handler(request)
        if verdict == "warn":
            result = self._append_warn_to_result(result, command)
        return result

    @override
    async def awrap_tool_call(
        self,
        request: ToolCallRequest,
        handler: Callable[[ToolCallRequest], Awaitable[ToolMessage | Command]],
    ) -> ToolMessage | Command:
        if request.tool_call.get("name") != "bash":
            return await handler(request)

        command, _, verdict, reject_reason = self._pre_process(request)
        if verdict == "block":
            reason = reject_reason or "security violation detected"
            return self._build_block_message(request, reason)
        result = await handler(request)
        if verdict == "warn":
            result = self._append_warn_to_result(result, command)
        return result
