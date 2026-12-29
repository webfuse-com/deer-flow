# PATCHES.md - Argus carry-list on top of upstream DeerFlow

This fork (`webfuse-com/deer-flow`, branch `argus`) carries a set of patches on
top of `bytedance/deer-flow`. This file is the source of truth for *what* we
carry, *why*, and the concrete condition under which each patch gets deleted,
so fork drift stays legible and every patch has a documented exit.

**Hard rule: any commit that adds, changes, or drops a patch updates this file
in the same commit.** A patch that is not in this file does not exist; a
section whose patch is gone is a bug in this file.

Rebuilt **2026-07-02** from `git log v2.0.0..2df36c99` after the v2.0.0
re-authoring. The pre-v2 numbering was unreliable (two #16s, a mislabeled #10,
a #7/#8 collision between the prompt blocks and the todo middleware). This
file is now canonical; where older documents disagree, the section notes the
alias. Baseline facts:

- Upstream base: `4f63a1bd0` (`bytedance/main`, 2026-12-29), reached by the
  merge-based sync of 2026-12-29 (acropolis `docs/DEERFLOW-SYNC.md`; previous
  base `44c5c96d2` of 2026-12-20, 266 upstream commits behind; before that
  `04f741060` of 2026-12-12; before that
  `579b12bbe` of 2026-11-28; before that
  `1c286b933` of 2026-11-21; before that
  `66f00e7b8` of 2026-10-25; before that
  `65a18618` of 2026-10-10,
  `fc26204d` of 2026-09-23, `3f0b6ecc` of 2026-09-11 and `3a967d4f` of
  2026-08-15). The 2026-07-02
  rebuild was against tag `v2.0.0` (`7e7f0410`), fork tip `2df36c99` (29
  commits, ~26 logical patches). Deployed pin: `/opt/argus/VERSIONS.md`.
- Sync 2026-09-11 in one line: retired #63 (its upstream original is now in
  the base), #80 (upstream ships `DEER_FLOW_SANDBOX_*` env knobs; the Argus
  profile moves to the gateway environment and the socket proxy) and the
  backend half of #67 (upstream #5041); re-expressed #20, #22, #33, #66,
  #68/#69, #75, #87 onto upstream's new designs. Each section carries a
  "Sync 2026-09-11" bullet; retired items are under "Dropped".
- Sync 2026-09-23 in one line: retired #3 (upstream keys read_file loop
  detection on the exact line window, #5578), #78 (upstream #5403) and the
  frontend half of #67 (upstream active-run recovery, #5536), so #67 is now
  only the `owningRunIsActive` subtask fallback; re-expressed #49's compact
  clarification into upstream's `RunInteractionPolicy`, #89 onto upstream's
  wider active-content classifier, #73's lock fast path into upstream's
  cancellation-safe `_acquire_gate_lock`, #75 onto `is_genuine_user_message`,
  and the Settings > Tools system-tools list into the Capability Center.
  Fixed on the merge: upstream #5581's download Bot returned None in webhook
  mode, which would have marked every inbound Telegram file unavailable on
  webhook stacks. Each touched section carries a "Sync 2026-09-23" bullet.
- Sync 2026-10-10 in one line: retired #96 (upstream #5671 journals
  middleware-answered tool results at the next model start), #87 and the MCP
  half of #86 (upstream compares only the MCP part of the config, so a
  byte-identical rewrite keeps cached tools and sessions), and #73's
  uncontended-lock shortcut (upstream #6511); added #105 (chat bindings stay in
  `channels/store.json`); re-expressed #20/#97 onto upstream's blob-backed,
  authorized view_image path, #49's omitted-item index under upstream's new
  early return (a silent textual stomp), #93 on upstream's MCP reconciliation,
  #30's agent override into `_resolve_message_assistant_id`. Fixed on the
  merge: the playbook fire did not await the now-async channel store (every
  Chronos fire would have 500'd), Telegram chunks are measured in UTF-16 units,
  `strip_asyncpg_only_options` lost its imports, disabled accounts are refused
  on the SSO path. Each touched section carries a "Sync 2026-10-10" bullet.
- Sync 2026-10-25 in one line: retired #58 (upstream #6935 deleted skill tool
  enforcement; #53 and #43 moved to the fork-owned `tools/agent_tool_policy.py`
  and `tool_policy.source` is accepted and ignored), #124 and #132 (decision
  d1: upstream #6998's `sandbox.prewarm`), #47 (decision d8: per-model
  `context_window` plus a fraction trigger; `per_model` accepted and ignored)
  and #93's MCP catalog refresh (decision d3: upstream #6734/#6795 per-server
  discovery; the receipt half stays as #93); thinned #37 (onto upstream
  #5080), #57, #65 (its UI half, decision d9), #89, #97 (onto #6828/#6829) and
  #153 (onto #7271); re-expressed #66 onto #7053, #74/#75 onto #6918's chunked
  compaction, #68/#94 onto #6804, #20 onto upstream's view_image budget, #122
  onto #7249, #128/#150 and coalesce onto #7104's run admission; re-ported #1
  (lost at the 2026-08-15 sync) inside #104 with a long-line guard; added #160
  (decision d2) and #161 (decision d10), and numbered unledgered carry as
  #162-#165. Fixed on the merge: unattended blank finals had ended as errors
  since the 2026-09-23 sync (#44, now silent at the model boundary), upstream
  #6791 ported into `_telegram_sender.py` (#40), a coalesced burst dropped the
  head message's fields (`unattended`, owner, report URL, ...) and would have
  leaked the other parts' dedupe claims, upstream's
  always-bound `inspect_run_status` is deferred (#60). Fork CI: upstream's
  four e2e shards, upstream's `test_browser_ci_runner.py` aimed at our
  `e2e-tests-shard` job, and skill-review-ci's new `skill-tests` job skips
  sync branches like `skill-review`. Each touched section carries a "Sync
  2026-10-25" bullet. Follow-up commits on the sync branch dropped #143-#146
  (decision d6) and #4, #5, #7/#18, #41, #42, #54 and #73's adaptive
  reasoning (decision d5), retired #91 (upstream #5159) and #35 (upstream
  #4622), thinned #61 to its two frontend lines and folded #79 into #110.
- Remote layout: `origin` = `webfuse-com/deer-flow` (the fork),
  `bytedance` = upstream. Sync against `bytedance`, never `origin/main`.
- Sync 2026-11-21 in one line: retired #92 (upstream #7668 carries
  `thinking_enabled` and `reasoning_effort` on subagents), #94 and #100
  (upstream #8248 made the per-tool frequency layer a metric that never warns
  or stops), #153 (upstream #7986 and #8396 grade a shell result by its exit
  status and dropped classification by words) and the queue half of #162
  (upstream #7729 Queue and Steer); thinned #68 to its identical-call gate,
  #82 and #83 to their ToolProgress halves, #111 to the store class and where
  a definition is kept; re-expressed #66 onto upstream #8356's shared timeout
  helper and onto `GOAL_RUN_HARD_STOP_REASONS` in `runtime/runs/schemas.py`,
  #74 next to upstream #8114's summary prompt, #163 onto upstream #7580's
  launch config, #164 around upstream #7619's `normalize_asyncpg_url`, #167
  onto upstream's conversation search dialog. Fixed on the merge: the owned
  shell received the unwrapped command (#1, #104), the run worker lost #133's
  auto-present call, two upstream Telegram send fixes (#7654 reply threads,
  #7990 flood waits) ported into `_telegram_sender.py` (#40), duplicate
  `thinking_enabled` keywords that did not compile, `browser_get_logs` passing
  a tool name where upstream now takes the launch config. Fork CI: the
  `backend-unit-tests` aggregate accepts shards skipped by upstream's change
  detection. The README is upstream's index; its five fork paragraphs are not
  carried into `docs/guide/`. Each touched section carries a "Sync 2026-11-21"
  bullet.
- Sync 2026-11-28 in one line: no patch retires on upstream's side (no new
  commit meets a Delete-when); #83 is marked RETIRED because the 2026-11-21
  sync had already removed both of its halves, and its stale
  `bash.inspection` example leaves `config.example.yaml`. Re-expressed #72's
  batch `str_replace` and #73's `workspace_patch` onto upstream #8662's
  `_replace_keeping_line_endings` (the helper they called is gone, and AIO
  reads now keep CRLF), #99's shell-grep fallback around upstream #8720's
  glob pre-filter and user-data ignore rules, #75's active request through
  upstream #7667's `_render_summary_prompt`, #120's launcher context next to
  upstream #8598's `subagent_enabled`, and #53's `allowed_tools` ceiling after
  upstream's `restrict_batch_continuation`. #68 now stops on upstream #8608's
  `capacity` tool error like `transient`. Combined without change: #10's
  coalescer and channel owners beside upstream's coordination dispatch, #15's
  SSO branch after upstream #8514's PAT scopes, #121's untraced-chat preload
  before upstream's combined storage sweeps, #174's tier keys in the
  runtime-only set that upstream #8485 cut `github_token` from. Six upstream
  migrations (0059 to 0064) arrive, all additive; `config_version` follows
  upstream to 68. Upstream's guidance grew, so the fork notes in the channels,
  MCP and sandbox `AGENTS.md` shrink to one-line pointers (6 KiB budget); four
  fork tests follow upstream's new `skill_storage` and `imported_history`
  arguments.
- Sync 2026-12-12 in one line: the durable-context half of #125 retires on
  upstream #7334 (a frozen snapshot plus appended `<durable_context_update>`
  messages, so every request extends the previous one), and #147 keeps only
  `contract_always` for tool-free requests (upstream #9171 adds the contract
  from the first call whenever tools are bound); #89's header-room part
  retires onto upstream #8793. Fixed on the way: upstream #8890 tears AIO
  sandboxes down by container id and reads only Docker's "No such container"
  as gone, which never matches Podman's wording, so every teardown would have
  stayed pending (#154 now reads Podman's 404 too); #156 used a constant
  upstream #8850 deleted (NameError on every marked read); every #72 batch
  edit hit upstream's new top-level `new_str` guard (AttributeError); #73's
  inspect and patch hashed and wrote back a failed AIO read (the bug upstream
  #9074 fixed in `str_replace`). `browser_get_logs` (#163) joins upstream
  #9169's remote-content set. Re-expressed: #1/#104 onto upstream's
  `_submit_command`, #101 inside upstream's lease scope, #171 onto the channel
  catalog (#9043), #175 inside the Slack rate-limit retry (#8854), #121 on the
  sanitizing Langfuse class (#8886), #66's `time_capped` beside
  `model_stream_interrupted` (#8934), #120's update clearing behind #8870's
  guard. Upstream's Telegram changes were binding and `/start` only, so
  nothing was ported into #40's sender. Two upstream migrations (0065, 0066)
  arrive, both additive; `config_version` follows upstream to 69 (#8886
  computer use). Upstream tests that assume fork-off defaults follow #104's
  wrapper and #162's suggestions default. Upstream's sandbox `AGENTS.md` now
  sits 5 bytes under the 6 KiB guidance budget, so the #72/#166 pointer
  leaves it (this ledger carries both) and #93's tools note shrinks.
- Sync 2026-12-20 in one line: #72's batch `str_replace` (`replacements`)
  retires onto upstream #9190's `edits` (one validated write, a per-edit
  placeholder guard); ordered edits with a per-entry `replace_all` stay
  available through #73's `workspace_patch`, which every Atlas stack binds.
  #130's hint exclusion folds into upstream #9327's
  `SYNTHETIC_HINT_MESSAGE_NAMES`, and #67's subtask fallback moves onto
  upstream #9494's `activeRunId` option. The sidebar patches (#65, #95, #116,
  #167) are re-expressed on upstream #8315's nav registry: the fork's entries
  live in `argus-nav-items.ts`, `NavTarget` gains `external` and `action`
  kinds, and Scheduled tasks and Capabilities gate through `isEnabled`. #168
  extends to upstream #8237's composer context ring, which neither chat page
  wires. Re-expressed: #44 onto upstream #9252's fallback circuits, #75's
  active request past todo reminders (#9314), #73's patch cap as its own
  constant. Fixed on the way: upstream's Scheduled tasks list (#9063) calls
  `list_by_user(..., include_latest_occurrence=...)`, which every Chronos
  stack's `ChronosTaskRepo` would have refused with a TypeError (the acropolis
  extension change lands first), and upstream #9492's pipe-into-shell check
  moved the acropolis overlay's sandbox-audit anchor. Upstream's Telegram
  files did not change, so nothing was ported into #40's sender. Two upstream
  migrations (0067, 0068) arrive, both additive; `config_version` follows
  upstream to 70 (per-model `fallbacks`). Upstream's middlewares `AGENTS.md`
  fits the 6 KiB guidance budget only without the fork's carry pointer, which
  leaves it. Fork tests follow upstream's model `fallbacks` and the fork's
  renamed shard job; the replay helper's step limit rises to 150 (the
  write/read replay now takes 101 steps).
- Sync 2026-12-29 in one line: #61 retires (upstream counts a lead agent's
  model turns, `lead_agent.max_turns`, and the web client no longer sends a
  step limit; the Atlas stacks keep their own `recursion_limit`, which switches
  the turn budget off). Re-expressed: #82's phase hints onto upstream's new
  hint queue, #20's described images behind upstream #9756's "a read succeeded
  this turn" rule, #109's editable soul on upstream's agent definitions and
  group shares, #74's ledger prompt with upstream's source labels, #68's gate
  beside upstream's new stagnation layer (`no_hard_stop_tools` covers it), #40's
  Telegram stream branch with upstream #9602 and #9633. Two fork defaults are
  stricter than upstream's: `loop_detection.stagnation_detection_enabled` and
  `suggestions.enabled` are off unless a stack turns them on. Fixed on the way:
  upstream #9404's single-edit snapshot path returned before #73's write mark,
  so every second `str_replace` on a file would have been refused, and #73's
  mark on write results hid endless identical appends from loop detection. The
  acropolis extensions follow in their own PR first (`must_exist` on the agent
  store, two keywords on the Chronos task repository). Upstream migrations 0069
  to 0072 arrive; `config_version` follows upstream to 72.

To see the live carry-list:

```
git fetch bytedance
git log --oneline v2.0.0..argus        # or bytedance/main..argus after a sync
git diff --stat v2.0.0..argus
```

Class legend: **generic-upstreamable** (fix or feature any deployment wants;
open the PR), **argus-additive** (new files, near-zero merge tax),
**argus-edit** (edits upstream files, the real carry cost),
**config-expressed** (a config field with upstream-default behavior; the code
half is upstreamable, the Argus behavior lives in project config).

## Table of contents

| Patch | Name | Class | Commit(s) |
|---|---|---|---|
| [#93](#patch-93) | declared operation receipts (lossless MCP `isError` for operation/1 tools); ~~MCP schema refresh~~ half RETIRED 2026-10-25 (decision d3, upstream #6734/#6795) | generic-upstreamable | this change |
| [#1](#patch-1) | the pane shell gets only commands it will run: no history expansion, no long lines, no silent drops (re-ported 2026-10-25 inside #104; the `set +H` form was lost at the 2026-08-15 sync) | generic-upstreamable | 9b025200, sync 2026-10-25 |
| [#2](#patch-2) | sandbox command cap as `SandboxConfig.command_max_chars` | config-expressed | 12362d06 |
| [#3](#patch-3) | ~~loop-detection read_file bucket as config field~~ RETIRED 2026-09-23 (upstream #5578) | config-expressed | 8bf18954 |
| [#6](#patch-6) | lead-agent prompt residual blocks | argus-edit | 2262cd29 |
| [#9-chain](#patch-9-chain) | Telegram streaming chain (stage-emoji + HTML + webhook + welcome) | argus-edit | eb379ae8, 152a3d5e |
| [#10](#patch-10) | Telegram channel-aware artifact presenter | argus-edit | eb379ae8 (file), 762b61eb (re-wire) |
| [#11](#patch-11) | PythiaRetrievalMiddleware (company-KB retrieval) | argus-additive | fe44c5ba |
| [#13](#patch-13) | uploads_middleware: steer images to `view_image` | argus-edit | c8d442a7 |
| [#14](#patch-14) | proactive channel notify endpoint | generic-upstreamable | 329bccf6 |
| [#15/#16](#patch-1516) | Caddy SSO trust + CSRF cookie mint | argus-edit | b11b3888 |
| [#20](#patch-20) | view_image vision-describe for non-vision leads | argus-edit | 576f5db7 |
| [#21/#24](#patch-2124) | channel-sender keys into ToolRuntime.context | argus-edit | 1be4c909 (shared with #30) |
| [#22](#patch-22) | Slack thread-context for replies under non-agent posts | argus-edit | 4aae74cd |
| [#23](#patch-23) | Slack progress-ack cleanup | generic-upstreamable | 999f71a8 |
| [coalesce](#patch-coalesce) | split-paste message coalescing | argus-additive | 8a67af3c |
| [#30](#patch-30) | scheduled-playbook fire + per-job agent & memory | argus-additive | 1be4c909, 3cc5491e |
| [#31/#32](#patch-3132) | unattended-silence: empty/filler turns | argus-edit | 488fe077 |
| [#33](#patch-33) | sandbox network-DNS mode: `container_network` (legacy `sandbox.network: <name>`), no host-port publish | generic-upstreamable | 7e238127, sync 2026-09-11 |
| [#34](#patch-34) | unattended-silence: narrated-silence announcements | argus-edit | 8bf85a9c |
| [#36](#patch-36) | surface `(No response from agent)` on blank final | argus-edit | 89ea4d2f |
| [#37](#patch-37) | retry a filler-only final turn + web display guard (the empty-final retry retired 2026-10-25 onto upstream #5080) | argus-edit | 4a19e4fe |
| [#38](#patch-38) | per-thread debug-sandbox link | argus-additive | 1aad692a, cd03995e, 2df36c99 (merge) |
| [#39](#patch-39) | checkpointer pool bounds | generic-upstreamable | f37b8292 (PR #4 squash-merge) |
| [#40](#patch-40) | Telegram send-path extraction to `_telegram_sender.py` | argus-edit (carry-negative refactor) | a8516b07 (PR #6 squash-merge) |
| [#43](#patch-43) | per-run allowed-tools from schedule frontmatter | argus-additive | this PR |
| [#44](#patch-44) | unattended-silence: an unattended blank final ends silently (at the model boundary since 2026-10-25), wider backstop; the httpx logging pin dropped 2026-10-25 (back-filled) | argus-edit | 8a256f7d |
| [#45](#patch-45) | delivery-report callback for scheduled playbook fires (back-filled) | argus-additive | 27a20421 |
| [#46](#patch-46) | `tool_search.exclude` — deferral opt-out for hot MCP tools (record back-filled) | config-expressed | 9803a9e3 |
| [#47](#patch-47) | ~~per-lead-model summarization overrides (back-filled)~~ RETIRED 2026-10-25 (decision d8: per-model `context_window` + fraction trigger) | config-expressed | 8e2b51b5, ca0cfe85 |
| [#48](#patch-48) | fail-closed Pythia retrieval ring (back-filled) | argus-edit | 8eec0f98 |
| [#49](#patch-49) | omitted-item index in list-shaped tool-output previews (back-filled) | argus-edit | 7dd2ed96 |
| [#50](#patch-50) | connector call proxy + app overlay-tools proxy (back-filled) | argus-additive | 8364d025 |
| [#51](#patch-51) | inline connector prompts on the playbook fire endpoint (back-filled) | argus-edit | 4bae86f6 |
| [#52](#patch-52) | scheduled fires deliver to root chats only (back-filled) | argus-edit | c10080d6 |
| [#53](#patch-53) | agent-level tool policy: an agent's `allowed_tools` is the run's ceiling whenever declared (`tool_policy.source` ignored since 2026-10-25, upstream #6935) (back-filled) | config-expressed | 457a984e |
| [#55](#patch-55) | SSO owner gate on single-citizen stacks | argus-edit | this PR |
| [#56](#patch-56) | Artifact "open in new window" button opens in new tab without download | generic-upstreamable | this PR |
| [#57](#patch-57) | tool_search's no-match reply says a directly bound tool is already bound (the prompt guidance retired 2026-10-25 with upstream #6935) | generic-upstreamable | this PR |
| [#58](#patch-58) | ~~Honor agent-source tool policy at runtime~~ RETIRED 2026-10-25 (upstream #6935) | argus-edit | this PR |
| [#59](#patch-59) | WebUI `onDisconnect: continue` | generic-upstreamable | this PR |
| [#60](#patch-60) | `tool_search.defer`: latency-tiered deferral for builtin tools (+`always_bind` alias; upstream's `inspect_run_status` always deferred since 2026-10-25) | config-expressed | this PR |
| [#61](#patch-61) | ~~WebUI `recursion_limit` 10000~~ RETIRED 2026-12-29 (upstream budgets model turns and the web client sends no step limit) | generic-upstreamable | this PR |
| [#62](#patch-62) | Telegram voice-note inbound via overlay Deepgram STT | argus-additive | this PR |
| [#64](#patch-64) | Config-gated subagent delegation posture | config-expressed | 09af0482 |
| [#65](#patch-65) | Sidebar navigation, running-title glyph and serialized Telegram stage cleanup (the chat UI half dropped 2026-10-25, decision d9) | argus-edit | this PR |
| [#66](#patch-66) | Salvage partial subagent work on timeout + per-run wall-clock deadline | generic-upstreamable | this PR |
| [#67](#patch-67) | Pending-subtask fallback for a rejoined active run (the rejoin itself retired into upstream #5536 on 2026-09-23; the backend disconnect half into upstream #5041 on 2026-09-11) | generic-upstreamable | this PR |
| [#68](#patch-68) | Loop-detection: result-aware hard-stop gating + `no_hard_stop_tools` | argus-edit | this PR |
| [#69](#patch-69) | Loop-detection: near-duplicate SUCCESS downgrades (content Jaccard) | argus-edit | this PR |
| [#70](#patch-70) | surface missing durable run-event storage (back-filled) | generic-upstreamable | 477d652a |
| [#71](#patch-71) | dynamic subagent-type listing in the `task` tool description (was the first #65) | generic-upstreamable | 7a7a3a64, d760d406 |
| [#72](#patch-72) | Atomic edit batching + soft execution-phase budgets | config-expressed | this PR |
| [#73](#patch-73) | Agent execution and context efficiency controls (adaptive reasoning dropped 2026-10-25, decision d5) | config-expressed | 71b4e515 |
| [#74](#patch-74) | Recursive completion-ledger compaction handoff | argus-edit | this PR |
| [#75](#patch-75) | Preserve active user request in compaction input | argus-edit | this PR |
| [#76](#reverted-patch-76) | reduce multi-file work-cycle churn (REVERTED 2026-08-31) | argus-edit | d29c414d, fb89651a |
| [#77](#reverted-patch-77) | optional write-file narration (REVERTED 2026-08-31) | argus-edit | 187d7e28, 8f1d49cb |
| [#78](#patch-78) | ~~Merge model profile and runtime constructor kwargs~~ RETIRED 2026-09-23 (upstream #5403) | generic-upstreamable | this PR |
| [#81](#patch-81) | Bash inspection/execution command classification library | argus-additive | this PR |
| [#82](#patch-82) | Bash inspection wiring for ToolProgress streak and loop-detection Layer 2 | config-expressed | this PR |
| [#83](#patch-83) | ~~Truthful meta-classify for wrapper errors; bash.inspection reset semantics~~ RETIRED 2026-11-28 (both halves gone with upstream #7986 and #8248 at the 2026-11-21 sync) | config-expressed | this PR |
| [#84](#patch-84) | SandboxAudit: redact credentials and hard-cap the audited command | argus-edit | this PR |
| [#85](#patch-85) | Config-gated line-numbered code outline in tool output synopsis | config-expressed | this PR |
| [#86](#patch-86) | Digest-only config-change detection so no-op rewrites don't stall run completion | argus-edit | this PR |
| [#87](#patch-87) | ~~Async MCP cache refresh so config changes never stall run completion~~ RETIRED 2026-10-10 (upstream MCP-only config comparison) | argus-edit | this PR |
| [#88](#patch-88) | Rings sharing: Internalize a thread or artifact from the chat header; shared threads render read-only in the viewer's own frontend | argus-additive | this PR |
| [#89](#patch-89) | UI round 2: ~~star brand mark~~ (test ids dropped 2026-10-25), Agora sidebar link, artifact header room, inline artifact viewing (sandboxed active content), lock/people share state glyphs | argus-edit | this PR |
| [#90](#patch-90) | Re-register a store-mapped thread the Gateway registry no longer knows | generic-upstreamable | this PR |
| [#92](#patch-92) | ~~Per-subagent `thinking_enabled` opt-in for custom agents and per-agent overrides~~ RETIRED 2026-11-21 (upstream #7668) | argus-additive | this PR |
| [#94](#patch-94) | ~~Loop-detection frequency warning is a checkpoint that names the hard limit, not a stop order~~ RETIRED 2026-11-21 (upstream #8248) | argus-edit | this PR |
| [#95](#patch-95) | `capability_center.enabled` config flag reported by `/api/features`; the frontend hides the Capability Center when off | argus-additive | this PR |
| [#96](#patch-96) | ~~Middleware-short-circuited tool results are journaled at the next model start, in order, not only at run end~~ RETIRED 2026-10-10 (upstream #5671) | argus-edit | this PR |
| [#97](#patch-97) | view_image context fits the many-image limits: images downscaled to a 1568 px long edge; a timed-out image call retries once without images (the 4-most-recent cap retired 2026-10-25 into upstream #6828/#6829) | argus-edit | this PR |
| [#98](#patch-98) | A lead-agent hard stop (loop, deadline, token budget) is replaced by one tool-free answer turn instead of a bare notice | argus-additive | this PR |
| [#99](#patch-99) | `AioSandbox.grep` falls back to one shell `grep` when the sandbox has no `/v1/file/grep` endpoint | argus-edit | this PR |
| [#100](#patch-100) | ~~Layer 2 frequency stop stretches (up to a ceiling) for listed search tools while their latest result is fresh~~ RETIRED 2026-11-21 (upstream #8248) | argus-edit | this PR |
| [#101](#patch-101) | Parallel tool calls that re-acquire the thread's sandbox in one step no longer crash the run (`replaces` marker instead of `Overwrite`) | argus-edit | this PR |
| [#102](#patch-102) | Telegram `/f/` report links name the thread's storage bucket (`/f/<user>/<thread>/<file>`) | argus-edit | this PR |
| [#103](#patch-103) | Open tabs stream runs they did not start: `GET /api/threads/activity` + the workspace subscribes and rejoins | argus-new | this PR |
| [#104](#patch-104) | Sandbox shell commands run with stdin from `/dev/null`; a no-change timeout and the bash tool say what the pinned image's ~120 s silence limit means | argus-edit | this PR |
| [#105](#patch-105) | IM chat-to-thread bindings stay in `channels/store.json` on every database backend (`channels.binding_store: json`, the fork default) | argus-edit | this PR |
| [#106](#patch-106) | The Jev memory pre-screen in `shadow` judges batches while staleness review or consolidation is on (only `enforce` can skip) | argus-edit | this PR |
| [#107](#patch-107) | Extensions can add a tab to every project page (`project-tab` surface slot) | argus-edit | this PR |
| [#108](#patch-108) | Open a project document full screen; save an edited text document as a new version | argus-edit | this PR |
| [#109](#patch-109) | `agent_storage.store_class`: a deployment-supplied agent store; the Agents API and `update_agent` ask the store about legacy layout, editable soul and source, and answer its refusals with their status | generic-upstreamable | this PR |
| [#110](#patch-110) | Agents page edits description and soul, links to where an agent is stored, and has New agent again | argus-edit | this PR |
| [#111](#patch-111) | `agent_storage.subagent_store_class`, `thinking_enabled` on managed subagents, and their storage location in the Subagents API and page | generic-upstreamable | this PR |
| [#112](#patch-112) | Extensions can add a tab to the Agents page (`agents-tab` surface slot) | argus-edit | this PR |
| [#113](#patch-113) | `channels.<name>.owner_email`: a channel locked to named senders runs every message as that web user, so its chats show in the web UI | argus-edit | this PR |
| [#114](#patch-114) | Project Settings: archive and delete in a separate danger zone; a project's `presentation.delete_notice` is shown and makes deletion need the name typed | argus-edit | this PR |
| [#115](#patch-115) | `scheduler.backend_class`: an external scheduler behind the Scheduled tasks API and page; `/api/features` reports what it supports | generic-upstreamable | this PR |
| [#116](#patch-116) | The Scheduled tasks page with an external scheduler: hides what it does not offer, sidebar entry instead of the Chronos link, header menu to switch a chat's schedule, schedule chats marked as scheduled | argus-edit | this PR |
| [#117](#patch-117) | A scheduled playbook fire shows as a "Scheduled run" card, and its delivery report names the thread it ran in | argus-edit | this PR |
| [#118](#patch-118) | A project whose files live in a repository: its presentation orders the tabs, turns Documents into Files (repository links, changes only in the writable folder, no Attach) and links the instructions; instructions and soul each say what they are for | argus-edit | this PR |
| [#119](#patch-119) | The scheduled-task form on an external scheduler: only the fields and schedule types it offers (`supports.once`, `supports.context`), the name fixed when editing | argus-edit | this PR |
| [#120](#patch-120) | Scheduled playbook runs in a web chat (`thread_id`, or `fresh` for a new chat each run, as the schedule's owner); an external scheduler's channels (`channel:<name>`) are a "where runs happen" choice | argus-edit | this PR |
| [#121](#patch-121) | Ariadne: Langfuse tracing that fails open, names the person and stack, masks images and credentials, and honours a per-chat off switch (`ariadne_tracing`, thread menu + Telegram `/notrace`); langfuse SDK 4.15.6; toolbar action groups icon-only, `spool` icon, one-click `toolbarAction` | argus-edit | this PR |
| [#122](#patch-122) | Project-scoped new chats on the agent chat page: `…/chats/new?project={id}` files the first message under the project and shows the project chip before it (shared `useProjectNewChat` + `ProjectAffiliationBadge`) | argus-edit | this PR |
| [#123](#patch-123) | Title generation off the critical path: `title.timeout_seconds` caps the title model call (local fallback title on expiry) and `title.background` lets the run continue while it runs (collected at a later model step or at run end) | config-expressed | this PR |
| [#124](#patch-124) | ~~`sandbox.prewarm`: a working thread's sandbox is reclaimed in the background at run start under the run's lease owner; the run-end fence drains it before releasing~~ RETIRED 2026-10-25 (decision d1: upstream #6998) | config-expressed | this PR |
| [#125](#patch-125) | `prompt_cache.durable_context_volatile_at_tail`: the durable-context parts that change during a run (ledger, active skills, artifact handles, task notes) render in a second hidden data message at the tail; goal and summary stay at the head | config-expressed | this PR |
| [#126](#patch-126) | Playbook fire `history: none`: a schedule's own IM topic (`sched:<id>`) gets a new thread per run in the same chat | argus-edit | this PR |
| [#127](#patch-127) | `run_limits.finalize_on_stop`: at a hard stop, a batch of only finalize tools (commit, schedule, present) runs once, then the run ends; build runs get commit-and-schedule warnings | config-expressed | webfuse-com/deer-flow PR 113 |
| [#128](#patch-128) | A Telegram run that errors is reported to Chronos as failed and the citizen gets a one-line notice, instead of staying silent | argus-edit | webfuse-com/deer-flow PR 113 |
| [#129](#patch-129) | "Command too long" names the length, the limit and write_file | argus-edit | webfuse-com/deer-flow PR 113 |
| [#130](#patch-130) | Skill auto-routing ignores framework-injected hints; `skills.mention_only_skills` route only on @name or /name | argus-edit + config-expressed | webfuse-com/deer-flow PR 113 |
| [#131](#patch-131) | `tool_search.bind_schedule_allowlist`: a playbook run binds its allow-listed tools instead of deferring them | config-expressed | webfuse-com/deer-flow PR 113 |
| [#132](#patch-132) | ~~`sandbox.prewarm_playbook_runs`: a playbook fire with sandbox tools prewarms on a new thread too~~ RETIRED 2026-10-25 (decision d1: upstream #6998) | config-expressed | webfuse-com/deer-flow PR 113 |
| [#133](#patch-133) | `artifact_delivery.auto_present`: unpresented outputs are presented instead of failing the run | config-expressed | webfuse-com/deer-flow PR 113 |
| [#134](#patch-134) | Subagents follow the #125 durable-context layout (rides `prompt_cache.durable_context_volatile_at_tail`) | config-expressed | webfuse-com/deer-flow PR 113 |
| [#135](#patch-135) | DeerMem update runaway guards: `max_tokens`, `request_timeout_seconds`, `max_retries`, `max_failed_batch_attempts` | config-expressed | webfuse-com/deer-flow PR 113 |
| [#141](#patch-141) | Cross-tab preferences sync: a storage event refetches only when another tab's value disagrees on a field both know, throttled to one read per 2 s (two tabs on different bundles ping-ponged GET /api/v1/auth/preferences at network speed) | argus-edit | this PR |
| [#142](#patch-142) | Open-mode sandbox replacement removes the restricted netproxy only when the sandbox itself was provisioned restricted (an engine proxy that admits only the stack's sandbox names refused the fixed `deer-flow-netproxy-*` stop, aborting every quarantine recycle) | argus-edit | this PR |
| [#147](#patch-147) | `prompt_cache.volatile_tail_models` (default `["local-qwen"]`): #125's tail layout only for the matched models, cloud models keep the head layout their caches can extend; `prompt_cache.durable_context_contract_always` (default: follows the #125 switch) puts the authority contract in the system message from call 1 | config-expressed | this PR |
| [#148](#patch-148) | DeerMem stores the model's memory update as plain text: summaries, fact content/category/sourceError and consolidations are unescaped exactly the one level the update prompt added, so literal entities in real memories survive (the update prompt's HTML escaping no longer grows one entity level per cycle); the duplicate-fact key ignores that escaping; one-off `backend/scripts/argus_repair_deermem_escaping.py` cleans stored memory with backups | generic-upstreamable | this PR |
| [#149](#patch-149) | A thread a channel creates (Telegram chat, scheduled fire, re-registered binding) records the agent its runs use as `agent_name`, without the `channel_agent_name` pin, so the web opens it on that agent's chat page instead of the default agent; one-off `backend/scripts/argus_backfill_channel_thread_agent.py` for existing rows | argus-edit | this PR |
| [#150](#patch-150) | A chat bound to a thread that was deleted after this process checked it: on "Thread <id> not found" the manager evicts its cached check, heals the binding as the first check does, retries the run once and tells the person the conversation starts over (not on an unattended fire); the thread DELETE route evicts the same caches | argus-edit | this PR |
| [#151](#patch-151) | An unattended run whose final text is a short closing note ("Brief delivered and topic log updated.") delivers the substantive text an earlier AI message of the same turn carried, followed by the note, instead of the note alone | argus-edit | this PR |
| [#152](#patch-152) | A final reply that is raw tool-call markup (`<tool_call>`, `<function=...>`, chat-template tokens, Claude and Kimi forms; on unattended runs also a bare JSON tool call) is not delivered: unattended runs with only trivial text left are reported failed and send nothing, an interactive reply that is nothing but markup becomes a one-line notice | argus-edit | this PR |
| [#153](#patch-153) | ~~A non-zero shell exit is graded by its trailing exit marker (126 permission, 127 not found, any other code including a 124 timeout `command_failed`, all model-recoverable), never by keywords in the command's output (a script that printed `mrr>500` read as an internal error and bash was blocked for the run)~~ RETIRED 2026-11-21 (upstream #7986, #8396) | argus-edit | this PR |
| [#154](#patch-154) | A removed sandbox reads as absent when the socket proxy's `GET /info` denial sits next to "no such object" (excused only when every queried name is reported missing), so a thread whose container was removed gets a new one instead of failing every file and shell tool | argus-edit | this PR |
| [#155](#patch-155) | The tool-receipt ledger renders at the end of the request for models with the cache-stable tail layout (#125/#147), so its sliding window stops making a self-hosted prefix cache re-read the conversation on every call after a subagent returns | config-expressed | this PR |
| [#156](#patch-156) | With `read_before_write.bash_reads_mark`, a successful pure-read bash call (`cat`, `head`, `tail`, `sed -n '<range>p'`) marks each file it printed as read at its current version, so an edit after a shell inspection is not blocked | config-expressed | this PR |
| [#157](#patch-157) | Telegram inbound file fetches (voice notes, photos, documents) use their own timeouts (connect 10 s, read 60 s, pool 10 s) and retry a network error once, never a `BadRequest`; the voice handler runs off the webhook (`block=False`); a failed voice fetch replies "couldn't fetch", not "couldn't transcribe", and logs its cause chain. | argus-edit | this PR |
| [#158](#patch-158) | The sandbox audit refuses a network client (`curl`, `wget`, `nc`, `telnet`, `ssh`, `http`) aimed at an IPv4 literal in 10.89.0.0/16 or 100.64.0.0/10, which the egress guard drops, with a message that says why and what to use instead | argus-edit | this PR |
| [#159](#patch-159) | The log URL redactor ends a URL at a JSON string's closing double quote, so structured lines such as `[SandboxAudit] {...}` stay valid JSON after redaction | argus-edit | this PR |
| [#160](#patch-160) | `task` has no model-visible `model_name`: only a person picks a subagent's model (decision d2, upstream #7249) | argus-edit | sync 2026-10-25 |
| [#161](#patch-161) | Settings > Models offers only the custom OpenAI-compatible endpoint: upstream's provider presets are hidden (decision d10, upstream #6757) | argus-edit | sync 2026-10-25 |
| [#162](#patch-162) | Client-side message queue while a run streams, and the running marker in the tab title (record back-filled 2026-10-25) | argus-edit | bb13d911, f2a855b4 |
| [#163](#patch-163) | `browser_get_logs` tool (console and page-error ring buffers) and `cdp_url: sandbox`/`auto` (attach Playwright to the thread's AIO sandbox browser) (record back-filled 2026-10-25) | argus-edit | 61aaa464, 1d109b9b |
| [#164](#patch-164) | `strip_asyncpg_only_options`: the asyncpg application URL drops libpq's `options` (record back-filled 2026-10-25) | generic-upstreamable | f04176f5 |
| [#165](#patch-165) | `GET /api/mcp/system-tools` and the read-only system-tools list in the Capability Center (record back-filled 2026-10-25) | argus-edit | 5312b012 |
| [#166](#patch-166) | `read_file` of a saved tool result (`/mnt/user-data/outputs/.tool-results/<name>`) is served from the thread's host outputs directory when the provider mounts thread data, so reading one back does not start a sandbox container | generic-upstreamable | this PR |
| [#167](#patch-167) | The command palette lists the stack's projects and groups that browser extensions contribute (`commandProviders`), and an Apps entry in the sidebar opens it and shows its shortcut | generic-upstreamable (hook) + argus (sidebar entry) | this PR |
| [#168](#patch-168) | Chat header: no token or context pill, Export and Artifacts are icon-only, and the Browser trigger appears only once the agent has browsed in the thread | argus-edit | this PR |
| [#169](#patch-169) | Filter chips on the Chats page (All, Mine, Scheduled, Telegram, In a project, Pinned, Builders, Artifacts); origin chips filter in the infinite-list page loop, flag chips through the search API's exact-match metadata filter | generic-upstreamable (origin and pin chips) + argus (Aeacus, legacy `:sched:` chat ids, Builders/Artifacts flags) | this PR |
| [#170](#patch-170) | Quarantine retirement of an open-mode sandbox (`complete_absent_teardown`) runs the strict restricted-mode teardown only when the sandbox's `deer-flow-netproxy-*` sidecar is actually listed, so the socket proxy's refusal of that fixed name no longer keeps the record and fails every new sandbox in the thread (extends #142 to the absent-sandbox path) | argus-edit | this PR |
| [#171](#patch-171) | `channels.slack.transport: relay`: a router holds the Slack app; the adapter builds no Socket Mode client, aims every WebClient at `relay_url`, and takes events on `POST /api/channels/slack/relay` (internal token) with the router's tier, trigger user and persona, the agent per tier from `tier_agents`; `owner_email` honoured without `allowed_users`; #22's bot label names each bot instead of "Pythia" | argus-edit | this PR |
| [#172](#patch-172) | A playbook fire with `channel: slack` on the relay transport delivers into the owner's DM, which the router names (`argus.owner`); an outbound without `thread_ts` posts as a new top-level DM message bound to the run's thread (`slack:<DM>:<root_ts>`), so a reply under it continues that run; synthetic topics skip #22 hydration; a refused Slack post reports `failed` (#45) | argus-edit | this PR |
| [#173](#patch-173) | A playbook fire (and a connector wake through it) accepts `channel: notify`, resolved at fire time from the Slack router's `argus.owner` channel list: `slack` delivers like #172, `telegram` takes the Telegram path, both deliver on Slack and mirror the final text to the Telegram root chat; no router answer falls back to Telegram; Telegram with no Telegram channel is 409; the response names the channel used | argus-edit | this PR |
| [#174](#patch-174) | The public tier for Slack channel threads: an image-held tier policy (`argus-tier-policy.json` at a hard-coded site-packages path; missing or invalid refuses the tier) picks the agent and caps the run: memory off, no subagents, skills or bootstrap, `user_email` stripped, the Pythia ring clamped, tools filtered after every append path (MCP only from allowlisted URLs) with a final bound-tool assertion and a call-time guard; applied last at the manager and at run admission so `session.context` cannot override it; bound to the DeerFlow thread in server-owned metadata so a later web, Chronos or atlas-mcp run there is restricted too; a built-in last MCP interceptor sets `X-Argus-Run-Tier` and withholds the Pythia caller token; `GET /api/channels/slack/relay/capabilities` for the router's probe | argus-edit | this PR |
| [#175](#patch-175) | The owner tier for Slack channel runs the router verified its owner triggered: the owner's agent (`tier_agents.owner`, else the default) and tools minus subagents and `update_agent`, memory never written (read-only or off), Pythia capped at internal; tools classed PUBLIC/WRITE/PRIVATE by the image policy's `tiers.owner` (default PRIVATE, MCP included); after the first PRIVATE read (or injected memory) only PUBLIC tools, `private_read_tools` and `self_write_tools` run (never egress or `write_tools`), and the run's answer is stamped, which Slack posts with `X-Argus-Turn-Private`/`X-Argus-Turn-Sources` for the router to draft to the owner; `owner` in the probe's `tiers` | argus-edit | this PR |
| [#176](#patch-176) | The owner tier gains an INTERNAL class for company data every colleague may read (Sentry, Sumo Logic, code and log search, growth, BigQuery, GitHub reads): `tiers.owner.internal_tools` from servers matching `internal_servers` (a `{stack}` path segment matches the stack's own atlas-mcp route) never taint, stay allowed after taint and keep the caller token; a PUBLIC tool may also come from an internal server. A call the gateway answered without running it (a marked tier-guard refusal, the deferred-tool gate) no longer taints the turn. The taint refusal names the call and the private sources and covers reads | argus-additive | this PR |
| [#177](#patch-177) | Slack thread context names its people: an author reads `Name (<@U…>)` and a mention in a text gains its name, from the names the router sends with `conversations.replies` (`user_name`, `people`); a person still shown as a bare mention gets one line telling the model never to guess a name | argus-edit | this PR |
| [#178](#patch-178) | Telegram approval cards for staged actions: a Telegram reply's metadata carries the ids of the actions its turn staged (a scheduled run's too), one card per action follows the final reply, and an Approve or Skip press is handed to the overlay, answered and shown on the card. What a card says, who may press and the calls to atlas-mcp live in the Argus overlay module `argus_telegram_actions`; without it Telegram behaves as before | argus-additive | this PR |
| [#179](#patch-179) | A playbook fire may name the `event` run tier (`tier: event`, the only value): the tier rides `metadata['argus_tier']` (and a fresh web chat's run context), so #174's policy picks the agent and caps the run, and the response echoes the tier. Refused at the route: no valid `tiers.event` policy or a missing agent (409), no `topic_id` of its own or an existing web chat (422), since admission binds the tier to the thread. `event` joins `POLICY_TIERS`, ranked above `owner` and below `private` and `public`. The policy entry and the caller are acropolis's (RFD 1768, slice 9) | argus-edit | this PR |
| [#180](#patch-180) | SQLite bootstrap is serialised across processes: an `flock` on `<db>.bootstrap.lock` beside the database is held for the whole reflect-and-act sequence (after the in-process lock, polled so the event loop stays free, kernel-released if the holder dies), so two uvicorn workers of one Gateway no longer race a migration. In-memory databases and platforms without `fcntl` keep the in-process lock alone. |
| [#181](#patch-181) | The startup thread-directory upgrade (upstream #8829) skips a thread link that resolves inside the data volume: the relative links acropolis's Telegram owner migration left at each moved thread's old path stay in place, are not counted as a second spelling of the thread, and no longer stop the gateway from starting. A link out of the volume, a linked bucket and `scripts/migrate_user_isolation.py` still refuse as upstream wrote it. |
| [#182](#patch-182) | Saved tool outputs (`.tool-results`, written and restored by ToolOutputBudgetMiddleware) are created with mode `0o644` under the umask instead of upstream #9401's `0o600`, so a mounted AIO sandbox, which reads them as its own user, can parse them in the shell again. Never group- or world-writable. |

Dropped / deferred / not-carried records are at the bottom, followed by the
carry budget ledger.

---

## Patch #1

**Patch #1 - The pane shell gets only commands it will run: no history expansion, no long lines, no silent drops** (re-ported 2026-10-25 inside #104)

- Class: generic-upstreamable in intent; the code works around our pinned
  sandbox image's tmux pane (`AioSandbox._noninteractive`, `_pane_refusal`,
  `_exec_shell` in `community/aio_sandbox/aio_sandbox.py`, the same builder as
  #104).
- History: the original `set +H;` prefix (9b025200) sat on the old v2.0.0
  lineage and was lost at the 2026-08-15 sync; the section stayed while the
  code was gone. The coordinator's live test on the pinned image
  (`localhost/argus/aio-sandbox:742062f9-poll1`, 2026-10-25) showed the bug
  live: `echo "<!DOCTYPE html>"` and `{ echo "#!/bin/bash" > f\n} </dev/null`
  print `bash: !...: event not found` and the call reports exit 0.
- Measured limits of the pinned image (argus-debug-sandbox, `POST
  /v1/shell/exec` without a session id, 2026-10-25). Method: send
  `{ x="<n chars>"; sleep 1.2; echo ${#x}\n} </dev/null` and time the call; a
  run takes over 1 s, a dropped command answers in about 0.4 s with
  `status=completed`, `exit_code=0` and empty output. Bisected: the whole
  command runs at 16,341 bytes and is dropped at 16,346 (ASCII; 9,000 two-byte
  characters, 17,670 bytes, is dropped), consistent with tmux's 16 KiB
  message limit; one line runs at 2,175 ASCII bytes and is dropped at 2,179
  (`é` 2,117/2,121, `€` 2,138/2,144, `中` 2,114/2,120: bytes, not display
  width). Constants `_PANE_COMMAND_MAX_BYTES = 16_000` and
  `_PANE_LINE_MAX_BYTES = 2_000` (coordinator reproduced: 2,000 runs, 2,200
  returns empty with exit 0). Each call without a session id gets a fresh
  shell; scoped subagent sessions keep `cd`/`export`.
- Intent: after #104's exemptions (empty, trailing backslash, parse-time
  builtins, comment-only), a body containing `!` or a line over 2,000 bytes
  is sent as `{ eval "$(base64 -d <<'__ARGUS_B64__'\n<base64, 76-char
  lines>\n__ARGUS_B64__\n)"\n} </dev/null` when that fits in 16,000 bytes: an
  `eval` string is never history-expanded, stdin stays `/dev/null`, `cd` and
  the exit status behave as before. Otherwise the plain brace group is sent.
  `_exec_shell` then asks `_pane_refusal(sent)`: a command over 16,000 bytes
  as sent, or one that still has a line over 2,000 bytes (an exempt command,
  or a long-line command too big to encode), is NOT sent; the call returns
  `Error: this command was not run: ...` naming the size or line length and
  pointing at write_file plus a short bash command, with `Exit Code: 1`
  (graded `command_failed`), and the client is never called. A heredoc, not
  `printf %s <b64> | base64 -d`: the one-line form is itself a long line and
  silently did not run from about 1.9 KB. A `!` command too big to encode
  (about 11.7 KB and up) but with short lines is sent plain as before: a `!`
  in a heredoc body or single quotes is never expanded (verified live).
- Scope: every legacy-shell path (`_exec_shell` is the only builder, used by
  `execute_command`, `_rotate_and_retry_shell` and
  `execute_command_in_scope`). `list_dir`'s `find` script (`shlex.quote`d
  paths, `[ ! -e`) and #99's one-line grep (about 985 bytes) are unaffected;
  `bash.exec` is a non-interactive subprocess and 404s on the pinned image.
  `sandbox.command_max_chars` (#2/#129, 25,000 on the fleet) rejects first;
  the pane guard fires between about 11.7 KB (encoded) or 16,000 bytes (plain)
  and 25,000. The atlas-template value could drop to 16,000 later so the #129
  message, which names the cap, fires first.
- Files: `backend/packages/harness/deerflow/community/aio_sandbox/aio_sandbox.py`
  (`_B64_DELIMITER`, `_PANE_COMMAND_MAX_BYTES`, `_PANE_LINE_MAX_BYTES`,
  `_longest_line_bytes`, `_noninteractive`, `_pane_refusal`, `_exec_shell`).
- Tests: `TestHistoryExpansionShell` in `backend/tests/test_aio_sandbox.py`
  (exact wrapped string for `<!DOCTYPE`; a short command without `!`
  unchanged; exemptions first; a real interactive `bash -i` fails the typed
  form and runs the wrapped one, `cd` lands, exit status 3 comes back; a
  heredoc with `#!` in its body writes the file; a 2,200-character line is
  encoded, decodes to the input and runs, 1,000 two-byte characters count as
  long and 1,900 ASCII do not; at upstream's default `command_max_chars`
  (10,000) the encoded `!` form fits and runs; a 500-line `!` heredoc too big
  to encode is sent plain and not refused; a 25k single line, 6,000 two-byte
  characters and a 16.8 KB multi-line command are refused; `execute_command`
  and `execute_command_in_scope` return the refusal with `Exit Code: 1`
  without calling the client; a short command reaches the client as
  `{ echo ok\n} </dev/null`). Live check of the final code on the pinned
  image: 2,200- and 9,000-character single lines and a multi-line command
  with a 3,000-character line all ran; before, all three silently did
  nothing.
- Delete-when: the pinned sandbox image runs commands with history expansion
  off (or non-interactively) and accepts long commands and lines (re-measure
  on every digest bump with the method above, then drop or retune the
  constants), or upstream does so.
- Upstream status: none (it works around our pinned image's tmux pane).
- Sync 2026-11-21: the owned shell path of upstream #7772 (`_exec_owned_shell`) now receives the wrapped command (`sent`), as the plain path does; the merge had handed it the raw command, so a `!` would have hit history expansion again.
- Sync 2026-12-12: `_noninteractive` (with #104) wraps the command upstream #8890's `_submit_command` sends, on the plain and the owned-shell path alike. Three upstream tests in `test_aio_sandbox.py` and `test_aio_sandbox_recovery_errors.py` expect the wrapped command, and `test_lazy_aio_skill_projection.py`'s fake backends read it through `_pane_command`.

## Patch #2

**Patch #2 - sandbox command length cap as `SandboxConfig.command_max_chars`**

- Class: config-expressed (RE-EXPRESS of the old `_MAX_COMMAND_LENGTH`
  10_000 -> 131_072 constant patch)
- Intent: The 10k default truncates legitimate large commands; Qwen routes
  ~20 KB heredocs (e.g. a self-contained HTML page) through bash in one shot.
  Adds `SandboxConfig.command_max_chars` (default 10000 = upstream, so purely
  additive) read by `SandboxAuditMiddleware` via a new `__init__`; Argus sets
  131072 in project config.
- Files: `backend/packages/harness/deerflow/agents/middlewares/sandbox_audit_middleware.py` (EDITED),
  `.../middlewares/tool_error_handling_middleware.py` (EDITED, 2 lines),
  `backend/packages/harness/deerflow/config/sandbox_config.py` (EDITED)
- Tests: `backend/tests/test_sandbox_audit_middleware.py` (EDITED, +cases)
- Delete-when: upstream ships `command_max_chars` (or an equivalent env/config
  knob) in a released tag; then only the value in project config remains and
  the code patch drops.
- Upstream status: none (designed to be upstreamable: default equals the
  upstream constant).

## Patch #3

**Patch #3 - loop-detection read_file bucket as `LoopDetectionConfig.read_file_bucket_size_lines`**

- Class: config-expressed (RE-EXPRESS of the old 200 -> 50 constant patch)
- Intent: Qwen makes surgical repeated reads of distinct sections of one file;
  with the 200-line bucket those hash as identical calls and trip the loop
  detector. Adds `read_file_bucket_size_lines` (default 200 = upstream),
  threaded from `from_config` into `_hash_tool_calls`/`_stable_tool_key`;
  Argus sets 50 in project config.
- Files: `backend/packages/harness/deerflow/agents/middlewares/loop_detection_middleware.py` (EDITED),
  `backend/packages/harness/deerflow/config/loop_detection_config.py` (EDITED)
- Tests: `backend/tests/test_loop_detection_config.py`,
  `backend/tests/test_loop_detection_middleware.py` (both EDITED, +cases)
- Delete-when: upstream ships the config field, or upstream's per-tool
  frequency overrides (PR #2711, merged) grow the expressiveness to state
  this in config alone.
- Upstream status: none (PR candidate; default equals upstream).
- Sync 2026-09-11: kept, re-threaded; upstream still hardcodes `bucket_size = 200`.
- Sync 2026-09-23: RETIRED. Upstream #5578 keys read_file on the exact
  normalized line window instead of 200-line buckets, which is the collision
  this patch worked around. The middleware plumbing is gone; the config field
  stays as an accepted, ignored key (documented DEPRECATED) because every
  atlas stack config still sets `read_file_bucket_size_lines: 40`. Delete-when
  for the field: atlas-template drops the key and `make atlas-update-all` has
  rolled it out. The #3 tests are replaced by one pinning that distinct
  sections hash apart and one pinning that the key loads but is ignored.
- Sync 2026-10-25: the field is still accepted and ignored. The atlas-template
  update prepared with this sync removes `read_file_bucket_size_lines: 40`;
  the field can go once that has rolled out to every stack.

## Patch #6

**Patch #6 - lead_agent/prompt: residual `<file_editing>` + `<debugging_when_stuck>` blocks**

- Class: argus-edit
- Intent: Qwen-specific prompt tuning: read_file before editing your own
  earlier output, avoid heredocs for files you may edit, edit deliverables in
  place, plus the full `<debugging_when_stuck>` instrument-first /
  reduce-surface decision rule for smaller models. The v2.0.0 re-port DROPPED
  the str_replace-over-write_file pillar because upstream now states it
  natively in `<critical_reminders>` (upstream #3195); only the residuals are
  carried. Pre-v2 this was two patches (#6 + #7); the todo-middleware commit
  claimed #7 (dropped 2026-10-25), so the merged prompt patch is #6 alone.
- Files: `backend/packages/harness/deerflow/agents/lead_agent/prompt.py` (EDITED; the most upstream-churned file we touch)
- Tests: `backend/tests/test_lead_agent_prompt.py` (EDITED, +cases)
- Delete-when: never cleanly (Qwen-specific tuning); re-express via a SOUL /
  agent-config prompt-section injection layer if upstream ships one, and check
  each sync whether upstream absorbed more of the guidance (as #3195 did).
  Surface: `lead_agent/prompt.py`.
- Upstream status: subsumed-watch (upstream absorbs pillars piecemeal, #3195
  precedent).
- Sync 2026-09-11: upstream re-expanded `<clarification_system>` (ea9b7014, "no sibling tool calls"); kept our one-paragraph form plus one sentence carrying that rule ("Do not call any other tool in the same turn as `ask_clarification`; sibling calls are dropped"). The other residual blocks auto-merged.
- Sync 2026-09-23: upstream moved clarification guidance into `agents/interaction_policy.py` (`RunInteractionPolicy`: interactive vs scheduled vs webhook runs). The prompt template now renders `{interaction_thinking_guidance}`, `{clarification_system}` and `{clarification_reminder}`; our one-paragraph `<clarification_system>` and the two compact "ask only when material" lines are the policy's INTERACTIVE strings, and the autonomous variants are upstream's, so scheduled and webhook runs gain the "assume, record, or BLOCK" guidance. `test_interaction_policy.py` and `test_lead_agent_prompt.py` assert our wording.

## Patch #9-chain

**Patch #9/#26a/#27/#28/#29 - Telegram streaming chain: stage-emoji + HTML + webhook + welcome**

- Class: argus-edit (the single biggest carry: ~90% of our upstream-file
  edited lines live in `app/channels/`)
- Intent: Telegram as a first-class Argus channel. Markdown -> Telegram-native
  HTML with a tag-safe 4096 chunker (`_telegram_format.py`); animated
  stage-emoji progress indicator instead of upstream's edit-in-place partial
  text (manager `_stage_from_chunk` derives received/thinking/planning/
  searching/working from the langgraph stream; suppressed on unattended
  turns); stage sends are fire-and-forget so Telegram API latency never stalls
  the stream loop (#26a/#27); webhook mode `POST /webhooks/telegram` kills the
  0-10s polling delay (#28, config-gated, polling stays as fallback; honor both
  `webhook:` and `webhook_mode:`, and `initialize()`/`start()` the PTB app in
  `_register_webhook_route` — without those, Atlas `webhook: true` falls through
  to polling and inbound `get_file` raises NetworkError while captions still
  arrive); grafts
  upstream's orthogonal v2 features (user-owned connection binding,
  bot-username stripping, /bootstrap + unknown-slash routing) and drops
  upstream's superseded text-stream helpers. The follow-up commit 152a3d5e
  restores the #28 sub-commits lost in the port: `/webhooks/` in auth
  `_PUBLIC_PATH_PREFIXES` + CSRF exemption (without them every webhook push
  403'd before reaching the route's own secret-token check). Numbering note:
  the commit subject also lists #10 and #24; those halves have their own
  sections. "#9" here is the telegram-core re-port label, NOT the dead
  langgraph_auth patch that older notes also called #9.
- Files: `backend/app/channels/_telegram_format.py` (NEW),
  `backend/app/channels/_telegram_sender.py` (NEW - since patch #40 hosts the
  telegram-side send path; state stays on the channel, shims in telegram.py),
  `backend/app/channels/telegram.py` (EDITED - since #40 a thin carrier:
  send/_send_running_reply/_send_running_reply_safe shims + webhook (#28) +
  welcome/lock (#17); upstream's superseded stream helpers restored verbatim
  as unreachable code),
  `backend/app/channels/manager.py` (EDITED),
  `backend/app/channels/message_bus.py` (EDITED, `OutboundMessage.progress_stage`),
  `backend/app/gateway/auth_middleware.py` (EDITED, 152a3d5e),
  `backend/app/gateway/csrf_middleware.py` (EDITED, 152a3d5e)
- Tests: `backend/tests/test_telegram_format.py` (NEW),
  `backend/tests/test_telegram_send.py` (NEW),
  `backend/tests/test_channels.py` (EDITED),
  `backend/tests/test_csrf_middleware.py` (EDITED, webhook-exemption regression tests).
  Carry-repair: `test_channels.py` TestTelegramInboundMessages locks `webhook:`
  vs `webhook_mode:`, initialize/start on the webhook route, no polling thread
  in webhook start, and gateway-loop `receive_file` when `_tg_loop` is unset.
- Delete-when: upstream's Telegram channel gains HTML/markdown rendering, a
  removable working-indicator/stage hook, and per-channel formatter extension
  points; realistically never as a whole. The exit path is FORK-REVIEW lever
  #1: upstream the design or move it behind a cleaner extension point. Since
  patch #40, upstream churn inside its own stream helpers merges clean (they
  are restored verbatim, unreachable); the remaining reconciliation surface on
  each sync is the three shim bodies, the webhook/welcome edits, and any
  upstream change to send()'s signature or OutboundMessage fields (locked by
  `test_telegram_sender_seam.py`).
- Upstream status: none.
- See also: patch #40 (send-path extraction).
- Sync 2026-09-23: upstream #5581 moved inbound downloads onto a dedicated loop-bound `_get_download_bot()`, which returned None without a Telegram loop. Webhook mode (every Atlas stack) runs PTB on the gateway loop and has none, so every inbound photo, document and voice note would have been "download unavailable". Fixed: with no Telegram loop the Application's own Bot is used (already bound to the gateway loop). Pinned by `test_receive_file_downloads_on_gateway_loop_when_webhook_has_no_tg_loop`. Upstream #5470's plain-vs-rich tests target `_upstream_send_superseded`/`_upstream_send_running_reply_superseded` (#40 fence). Found while there, NOT fixed: the live `_telegram_sender` HTML renderer turns spaced asterisks (`2 * 3 * 4`) into italics.
- Sync 2026-10-25: `stop()` is upstream's bounded cleanup-future version (#6810/#6772). Webhook mode has no Telegram loop, so `stop()` runs upstream's own `_shutdown_telegram_resources()` on the gateway loop (its owner loop in webhook mode) within the same `TELEGRAM_SHUTDOWN_TIMEOUT_SECONDS` deadline; that replaces our bare `application.stop()/shutdown()` and also shuts the application's bot down. Our `_send_running_reply`/`_send_running_reply_safe` shims sit next to upstream's `_bootstrap_telegram`. The Telegram streaming branch records upstream #7104's `gap` event (a reused run whose replay is gone); without it a Telegram redelivery answered "(No response from agent)" instead of the admitted turn. `channels/AGENTS.md` takes upstream's rewritten bullets plus our voice (#62/#157), webhook and #40 fence clauses; upstream's sentence about the edit-in-place "Working on it..." target was dropped because it describes the fenced path. Tests: `test_webhook_start_does_not_spawn_polling_thread` (the fake application models PTB's `running`, `updater.running` and `bot.shutdown`, and asserts the bot is shut down); `test_reused_stream_with_a_replay_gap_replies_from_thread_state` parametrized over feishu and telegram.
- Sync 2026-12-12 (#17 welcome): `/start` answers through upstream #9039's `update.effective_message`, so an edited `/start` gets the Atlas welcome too.

## Patch #10

**Patch #10 - Telegram channel-aware artifact presenter**

- Class: argus-edit (new file + a small, historically fragile manager seam)
- Intent: For Telegram, `present_files` HTML/SVG reports become viewable links
  to the per-stack `/f/` nginx fileserver (raw file suppressed) instead of
  unrenderable downloads; other binaries are linked + attached; orphan
  viewable artifacts (mtime-detected, `_ORPHAN_PRESENT_EXTS` only) are
  auto-presented. **Sync trap, do not repeat:** the v2.0.0 rebase note
  recorded #10 as "supports_streaming override, dropped as subsumed". That was
  a mislabel. #10 is THIS presenter and was NOT subsumed: the rebase carried
  `_artifact_presenter.py` but upstream's owner-scoping refactor (#3579) had
  rewritten `_prepare_artifact_delivery` and silently dropped the Telegram
  hand-off, regressing every atlas stack to bare-filename delivery. Re-wired
  in 762b61eb: `_prepare_artifact_delivery` regains its `channel_name` param
  beside the #3579 `user_id` kwarg, both ChannelManager call sites pass
  `msg.channel_name`. Do not treat #10 as obsolete on the next sync.
- Files: `backend/app/channels/_artifact_presenter.py` (NEW, via eb379ae8),
  `backend/app/channels/manager.py` (EDITED, the hand-off seam, 762b61eb)
- Tests: `backend/tests/test_artifact_presenter.py` (NEW; includes 2
  manager-seam regression tests added in 762b61eb precisely so a future
  upstream rewrite of `_prepare_artifact_delivery` fails loudly)
- Delete-when: upstream grows a per-channel artifact-presentation hook in the
  delivery path; the `/f/`-link behavior itself is Argus product behavior
  (depends on our per-stack fileserver) and would be re-expressed against that
  hook, not deleted.
- Upstream status: subsumed-watch (upstream #3579 rewrote this seam once
  already and cost us the wiring; watch it every sync).

## Patch #11

**Patch #11 - PythiaRetrievalMiddleware: deterministic company-KB retrieval**

- Class: argus-additive
- Intent: On the first model call of a turn, POST kb-api `/{project}/answer`
  and inject the returned cited context blocks via
  `wrap_model_call` + `request.override()` (non-persisting: the
  `[pythia-kb-context]` block reaches the model for that call only and never
  renders in UI/exports/checkpoints). Thin client: routing lives server-side
  in kb-api. Adds `AgentConfig.pythia_ring` (a server-side ring CEILING
  enforced by kb-api) and a gateway-signed `caller_token`
  (`PYTHIA_CALLER_SIGNING_SECRET`, byte-identical format to kb-api's
  verifier). Gated by `PYTHIA_ROUTER_INJECT` (alias
  `PYTHIA_RETRIEVAL_ENABLED`), so it degrades cleanly on stacks that don't
  use it.
- Files: `backend/packages/harness/deerflow/agents/middlewares/pythia_retrieval_middleware.py` (NEW),
  `backend/packages/harness/deerflow/agents/lead_agent/agent.py` (EDITED, wiring),
  `backend/packages/harness/deerflow/config/agents_config.py` (EDITED, `pythia_ring`)
- Tests: `backend/tests/test_pythia_retrieval_middleware.py` (NEW; pins ring
  gating, the token contract, context formatting, per-turn dedup)
- Delete-when: never - core product behavior (Pythia company-KB answers).
  Re-express the `build_middlewares` wiring as a plugin registration when
  upstream #3809 ships; drop only if DeerFlow gains a first-class pre-model
  retrieval hook that can call an external router.
- Upstream status: none (wiring: subsumed-watch on #3809).

## Patch #13

**Patch #13 - uploads_middleware: steer uploaded images to `view_image`**

- Class: argus-edit
- Intent: The frontend uploads images by path, never as inline `image_url`
  blocks, so `view_image` is the only route to the pixels; upstream's
  read_file/grep/glob guidance left vision-capable models unable to see an
  uploaded screenshot. Emits per-image `view_image(image_path=...)` guidance
  in `_format_file_entry` and suppresses the trailing doc-search block when
  every uploaded file is an image. Non-image entries byte-for-byte unchanged.
- Files: `backend/packages/harness/deerflow/agents/middlewares/uploads_middleware.py` (EDITED)
- Tests: `backend/tests/test_uploads_middleware_core_logic.py` (EDITED, +cases)
- Delete-when: the frontend inlines image uploads as `image_url` content
  blocks (no tool round-trip needed), OR upstream's uploads guidance becomes
  image-aware.
- Upstream status: none.

## Patch #14

**Patch #14 - gateway/routers/channels: proactive notify endpoint**

- Class: generic-upstreamable
- Intent: `POST /api/channels/{name}/notify` publishes a synthetic
  `InboundMessage` onto the channel bus so scheduled jobs (Atlas briefing,
  Chronos turns) ride the full real-user channel pipeline: thread mapping,
  agent turn, formatting, artifact delivery, reply threading. Guarded by the
  internal service token specifically; an SSO session is NOT accepted because
  the caller chooses `chat_id`/`user_id` (impersonation otherwise). v2.0.0
  already widened the router imports, so only the endpoint body is appended.
- Files: `backend/app/gateway/routers/channels.py` (EDITED, additive endpoint)
- Tests: `backend/tests/test_channel_notify.py` (NEW)
- Delete-when: upstream grows a proactive/outbound message API for channels
  (a send-without-inbound surface in `app/channels/`).
- Upstream status: none (PR candidate per FORK-REVIEW).
- Sync 2026-10-25: kept; the endpoint is appended after upstream's leader-lease restart decline (#6843), and `service.get_channel` still exists.

## Patch #15/#16

**Patch #15/#16 - trust Caddy SSO identity + mint the CSRF cookie for SSO sessions**

- Class: argus-edit
- Intent: #15: the gateway authenticates off the edge-verified `X-Auth-Email`
  header, trusted ONLY when the request carries the matching
  `X-Auth-Proxy-Secret` (constant-time compare vs `DEER_FLOW_SSO_PROXY_SECRET`,
  fail-closed when unset), auto-provisioning the user by email as an `elif`
  branch in v2.0.0's internal/access_token/auth_disabled/401 ladder; `/me`
  prefers the middleware-resolved user; the frontend SSR `/me` fetch forwards
  the SSO headers. Kills the second login behind Caddy and unifies the
  identity #11's caller tokens use. #16: the double-submit `csrf_token` cookie
  was only minted on local-login POSTs, which SSO citizens never make; a
  trusted-SSO request with no cookie is treated as first contact - skip the
  double-submit rejection for that one request and mint the cookie. Same
  proxy-secret gate, so both branches are inert without the secret.
- Files: `backend/app/gateway/sso_auth.py` (NEW),
  `backend/app/gateway/auth_middleware.py` (EDITED),
  `backend/app/gateway/csrf_middleware.py` (EDITED),
  `backend/app/gateway/deps.py` (EDITED, `resolve_or_provision_sso_user`),
  `backend/app/gateway/routers/auth.py` (EDITED),
  `frontend/src/core/auth/server.ts` (EDITED)
- Tests: `backend/tests/test_sso_auth.py` (NEW, 5 cases)
- Delete-when: upstream gains a first-class reverse-proxy-auth / trusted
  identity-header mode covering both the gateway and the SSR auth check; #16
  falls automatically with #15. Until then this is core deployment behavior
  for every SSO-fronted stack. Surface: the gateway auth ladder (rewritten
  once already in v2.0.0; expect to re-place the branch each major sync).
- Upstream status: none.
- Sync 2026-10-10: an operator-disabled account (upstream `users.disabled`, migration 0039) is refused on the SSO path with a 403 (`ACCOUNT_DISABLED`), as upstream refuses it on cookie, bearer and internal-owner paths; 403 because a 401 would loop the browser through Google. Test: `test_sso_disabled_account_is_refused`.
- Sync 2026-10-25: extended for upstream #6641's login reason: on the SSO path `frontend/src/core/auth/server.ts` returns `{ tag: "account_disabled" }` when the gateway's 403 body says `account_disabled`; any other refusal still falls through to the no-session path. Before, a disabled SSO citizen got a plain login form. Tests: `frontend/tests/unit/core/auth/server.test.ts` (new block "trusted SSO headers without a session": authenticates off the forwarded headers, a disabled SSO account gets `account_disabled`, another 403 falls back to unauthenticated; upstream's account_disabled and email-contract blocks gain a `headers()` mock).

## Patch #55

**Patch #55 - SSO owner gate: a verified identity is not an authorized one**

- Class: argus-edit
- Intent: patch #15 made the gateway trust the edge's `X-Auth-Email` and
  auto-provision the user by email. That is right for authentication and wrong
  for authorization on a **single-citizen** stack, where the run executes AS the
  owner: `argus_caller_token` signs the knowledge-ring caller token with the
  stack's `PYTHIA_CALLER_EMAIL`, the gateway env holds that citizen's
  Gmail/GitHub/Asana credentials, and the sandbox mounts their personal
  knowledge ring read-write. So a different citizen arriving with a perfectly
  valid SSO header was silently given an account and, through the agent, the
  owner's mail, notes and rings. `sso_email_allowed()` compares the verified
  email against the stack owner and refuses **before**
  `resolve_or_provision_sso_user`, so a rejected visitor leaves no user row.
  Exempt by name: projects whose `ARGUS_PROJECT` is not `atlas-*` (e.g. `pythia`)
  are legitimately multi-citizen and carry no owner. Exempt by path: the
  shared-app API prefixes (`/api/apps/`, `/api/connectors/`, `/api/transformers/`)
  stay open to any authenticated citizen, because apps are shareable by design
  and the Argus edge proxies them from the `apps-<owner>` origin into the
  owner's gateway. An `atlas-*` stack that declares no owner fails **closed**
  (SSO trust off, local login remains as break-glass) rather than degrading to
  "anyone authenticated". Returns 403, not 401: the SPA keys its login redirect
  off the status, so 401 would bounce a rejected citizen through Google and back
  into the same refusal forever.
- Deployment note: this is the SECOND layer. The primary control is the Argus
  edge, which 403s a non-owner before the request reaches this gateway. This
  patch covers what the edge cannot: a direct `argus-net`/tailnet caller holding
  the proxy secret, and any future edge misconfiguration.
- Files: `backend/app/gateway/sso_auth.py` (EDITED),
  `backend/app/gateway/auth_middleware.py` (EDITED)
- Tests: `backend/tests/test_sso_auth.py` (11 new cases),
  `backend/tests/test_auth_middleware.py` (2 new cases)
- Delete-when: upstream grows a first-class tenancy model where a deployment can
  declare "this instance belongs to exactly one principal" and the auth layer
  enforces it. Falls together with #15, which it constrains. Surface: the same
  auth ladder #15 edits, so expect to re-place both on a major sync.
- Upstream status: none. Arguably upstreamable as an opt-in
  `AuthConfig.sso_single_owner` field; not offered yet because the guest-path
  allowlist is Argus-shaped (it names our app-tier routes).

## Patch #56

**Patch #56 - Artifact "open in new window" button opens in new tab without forced download**

- Class: generic-upstreamable
- Intent: In the artifact detail view, the "open in new window" action previously called
  `window.open(url, "_blank", "noopener,noreferrer")` followed by `if (w) w.opener = null;`.
  Passing the windowFeatures argument string caused browsers to open the link in a popup/new window
  or trigger download handling instead of opening a standard browser tab. Removing the features
  argument lets `window.open(url, "_blank")` cleanly open the artifact inline in a new browser tab.
- Files: `frontend/src/components/workspace/artifacts/artifact-file-detail.tsx` (EDITED)
- Tests: `frontend/tests/unit/core/artifacts/` (Rstest suite passes)
- Delete-when: upstream adopts standard new-tab opening for artifacts.
- Upstream status: clean generic PR candidate.

## Patch #57

**Patch #57 - Policy-aware guidance for directly bound tools**

- Class: generic-upstreamable
- Intent: Build-time tool assembly knows which tools are configured as directly
  bound, but `SkillToolPolicyMiddleware` can hide any of those schemas from one
  model call. The previous prompt and `tool_search` no-match response called all
  configured direct tools "ALREADY active" and told the model to call them
  directly. That was false after policy filtering and made Kimi repeatedly search
  for `bash`, then claim the runtime would not let it invoke Bash. Guidance now
  uses the model's current tool list as the authority: direct-call a non-deferred
  tool only when its schema is present; if absent, policy made it unavailable and
  `tool_search` cannot restore it. The prompt no longer enumerates every configured
  direct tool, reducing noise and avoiding claims about policy-hidden schemas.
- Files: `backend/packages/harness/deerflow/tools/builtins/tool_search.py` (EDITED)
- Tests: `backend/tests/test_deferred_setup.py`
  (`test_tool_search_for_a_directly_bound_tool_says_to_call_it`,
  `test_tool_search_limit_error_wins_over_the_bound_reply`),
  `backend/tests/test_tool_search.py`
  (`TestDeferredToolsPromptSection::test_section_lists_only_deferred_names`)
- Delete-when: upstream's tool_search no-match reply tells the model a
  requested tool is already bound.
- Upstream status: clean generic PR candidate.
- Sync 2026-10-25: THINNED. Upstream #6935 deleted `SkillToolPolicyMiddleware`, so no policy hides a bound schema from one call any more and the policy premise is gone. Dropped: the `<direct-tool-guidance>` block and the `directly_bound_names` parameter of `get_deferred_tools_prompt_section` (upstream's docstring and signature restored), `apply_prompt_template(directly_bound_names=)` in `agents/lead_agent/prompt.py` and its computation in `agent.py`, the `direct-tool-guidance` entry in `input_sanitization_middleware.py` `_BLOCKED_TAG_NAMES`, and the "runtime policy does not allow it" sentence. Kept: the no-match reply for a directly bound tool, now `_no_match_reply()`, called from the `else` branch of upstream #6676's `try/except ToolSearchLimitError` (a budget stop wins): "Tool(s) 'X' are directly bound, not deferred, so tool_search cannot promote them. Call them directly with the schema in your tool list. Do NOT retry tool_search for them." The system prompt loses the guidance block: expect one prefix-cache miss per stack at rollout.

## Patch #58

**Patch #58 - Honor agent-source tool policy at runtime**

- Class: argus-edit
- Intent: Patch #53 makes `tool_policy.source: agent` authoritative: agent
  `allowed_tools` plus a schedule's run-scoped list gate tools, while skill
  `allowed-tools` is documentation only. The upstream runtime
  `SkillToolPolicyMiddleware` was still installed unconditionally, so a skill
  loaded in an earlier turn persisted in `skill_context` and silently removed
  tools from later model calls. In the production failure, loading
  `ticket-management` removed `bash` from Kimi's schema despite Atlas having an
  unrestricted agent policy. The lead now installs runtime skill filtering only
  for the default `skills` source and applies the agent/schedule ceiling before
  authorization and deferred-tool assembly under the `agent` source.
- Files: `backend/packages/harness/deerflow/agents/lead_agent/agent.py` (EDITED)
- Tests: `backend/tests/test_lead_agent_model_resolution.py`,
  `backend/tests/test_tool_policy_agent_source.py` (EDITED)
- Delete-when: upstream supports an agent-level tool-policy source with the same
  tri-state and run-scoped schedule semantics.
- Upstream status: none; the policy source is Argus-specific configuration.
- Sync 2026-10-25: RETIRED. Upstream #6935 (0d73798be) deleted `skills/tool_policy.py` and `SkillToolPolicyMiddleware`: skill `allowed-tools` is metadata only, so no runtime skill filter remains to switch off. The `source == "skills"` guard in `build_middlewares` is gone (upstream's side of the conflict); `test_agent_tool_policy_keeps_persisted_skill_context_from_hiding_bash` and our skill-policy chain test were dropped from `test_lead_agent_model_resolution.py` (upstream's `durable_idx == activation_idx + 1` taken). The agent ceiling itself stays in #53.

## Patch #59

**Patch #59 - WebUI `onDisconnect: continue`**

- Class: generic-upstreamable
- Intent: Web `thread.submit` never sent `onDisconnect`, so Gateway used
  `on_disconnect=cancel`. Unmounting `useStream` (thread switch, tab close)
  dropped SSE and `sse_consumer` cancelled the worker. Both submit paths now
  send `WEB_THREAD_SUBMIT_STREAM_OPTIONS` (`streamResumable: true`,
  `onDisconnect: "continue"`). Stop still `thread.stop()` → cancel. Gateway
  HTTP default stays `cancel`. Sandbox `idle_timeout` is independent.
- Files: `frontend/src/core/threads/submit-stream-options.ts` (NEW),
  `frontend/src/core/threads/hooks.ts` (EDITED),
  `backend/docs/STREAMING.md` (EDITED)
- Tests: `frontend/tests/unit/core/threads/submit-stream-options.test.ts` (NEW),
  `frontend/tests/unit/core/api/stream-mode.test.ts` (EDITED; sanitizer must
  keep `onDisconnect` while still stripping `streamResumable`)
- Delete-when: upstream WebUI sends `onDisconnect: continue` on every submit
  path, or Gateway defaults to continue for stream clients.
- Upstream status: clean generic PR candidate.
- Sync 2026-10-25: code kept. `frontend/src/AGENTS.md` is upstream's byte for byte (49,136 of 49,152 B), so its line is carried here instead: "`onDisconnect` is forwarded (WebUI sends `"continue"` via `WEB_THREAD_SUBMIT_STREAM_OPTIONS`)." `backend/app/gateway/AGENTS.md` carries no fork text either (equal to upstream); `backend/docs/STREAMING.md` keeps its paragraph.
- Sync 2026-11-21: its one test moved into upstream's consolidated `tests/test_mcp_routing.py` (#8372).

## Patch #60

**Patch #60 - `tool_search.defer`: latency-tiered deferral for builtin tools (+ `always_bind` alias)**

- Class: config-expressed (default `defer: []` keeps upstream behavior
  byte-identical; `always_bind` is a pure alias for `exclude`).
- Intent: Deferral eligibility was hardcoded to MCP-tagged tools, so builtin
  suites whose intrinsic latency dwarfs one promotion round-trip (the 9
  `browser_*` tools: ~1.1K tokens of schema on every model call vs a
  seconds-long browser spin-up) could not be moved to the discoverable path.
  `tool_search.defer` (fnmatch on final names) extends deferral to non-MCP
  tools: name-only in `<available-deferred-tools>` until promoted, still
  graph-registered so in-process execution is unchanged. `always_bind`/
  `exclude` wins over `defer` for the same name. Tagging the builtin objects
  was rejected: they are process-global singletons and metadata mutation
  leaks across agent builds. Documented limitation (pinned by test): keyword
  auto-promotion never covers deferred builtins — routing metadata exists
  only for MCP servers — so they promote via explicit `tool_search` only.
- Files: `backend/packages/harness/deerflow/config/tool_search_config.py`
  (EDITED: `defer` field, `always_bind` alias),
  `backend/packages/harness/deerflow/tools/builtins/tool_search.py` (EDITED:
  shared `_is_deferrable()` used by setup AND the fail-closed guard so the
  two predicates cannot drift), the four assemble call sites
  (`agents/lead_agent/agent.py` x2, `client.py`, `subagents/executor.py`),
  `config.example.yaml`, `backend/README.md`.
- Tests: `backend/tests/test_deferred_setup.py` (+TestDeferPatterns: match,
  always_bind-beats-defer, defer-without-MCP, guard parity, config alias),
  `backend/tests/test_deferred_filter_middleware.py` (+deferred-builtin
  hide/promote), `backend/tests/test_mcp_routing_auto_promote.py`
  (+deferred-builtin-is-NOT-auto-promoted pin).
- Delete-when: upstream ships a source-agnostic deferral eligibility config
  (or defers builtins natively); then only the values in project config
  remain.
- Upstream status: clean generic PR candidate (nothing argus-specific in the
  mechanism; the argus-specific part is the `browser_*` value in stack
  config).
- Sync 2026-10-25: kept. Upstream #6977 (decision d4, accepted without an opt-out) scopes promotions to the user turn, so a deferred builtin now needs re-promotion every user turn, like an MCP tool. Tests: `test_deferred_filter_middleware.py::TestDeferredBuiltins::test_promoted_builtin_schema_restored` moved to the turn-scoped state shape, new `::test_builtin_promotion_resets_on_the_next_user_turn`.
- Sync 2026-10-25, `inspect_run_status` (rides this patch's mechanism, no own number): upstream #7297 (3802db339) binds `inspect_run_status` on every model call of every agent, and the atlas agent declares no `allowed_tools`, so it would cost its schema on every call. `ALWAYS_DEFERRED_BUILTINS = {"inspect_run_status"}` in `tools/builtins/tool_search.py` joins `_is_deferrable` (setup and the fail-closed guard). `always_bind`/`exclude` still wins; with `tool_search.enabled: false` upstream's binding is unchanged. The tool stays graph-registered and promotes through an explicit `tool_search` only. Files: `tools/builtins/tool_search.py`, `config.example.yaml` (one comment line). Tests: `test_deferred_setup.py::TestInspectRunStatusDeferred` (deferred without any `defer` pattern, `always_bind` keeps it bound, disabled tool_search keeps upstream's binding, the fail-closed guard covers it). Delete-when for this part: upstream defers `inspect_run_status` or lets config opt out of binding it.

## Patch #66

**Patch #66 - Salvage partial subagent work on timeout, and bound a run by wall clock**

- Class: generic-upstreamable (nothing argus-specific; both halves are gaps in
  upstream's own guard model).
- Why: atlas-nicholas thread `5a3be3f1` (2026-08-26) spent **60 minutes,
  36.6M tokens and 115 LLM calls** on one user turn and delivered nothing.
  Two independent defects, both upstream:

  1. **Timeout discarded all work.** Six `architect` subagents were dispatched;
     three hit `timeout_seconds` at 600s. `executor.py`'s `FuturesTimeoutError`
     branch stamped `TIMED_OUT` and cancelled without ever reading
     `result.ai_messages`, which was in scope and held ~140 captured messages.
     The lead received the string `"Task timed out. Error: Execution timed out
     after 600 seconds"` and nothing else, then `cleanup_background_task()`
     freed the buffer. Roughly 28M subagent tokens bought zero information.
     The salvage precedent already existed 200 lines above in the same file:
     `GraphRecursionError` recovers the trailing partial and reports
     `COMPLETED` + `stop_reason="turn_capped"`.
  2. **Nothing watched the clock.** `recursion_limit: 10000` was 20% consumed.
     `TokenBudgetMiddleware` was disabled on that stack for a sound reason
     (cumulative token counting grows ~quadratically with turns, so a cap tight
     enough to catch a runaway truncates legitimate deep work mid-artifact).
     `LoopDetectionMiddleware` is call-shaped: Layer 1 hashes tool *arguments*,
     so re-researching the same question with varied commands never repeats a
     hash, and Layer 2 is a per-tool volume cap. Nothing measured elapsed time.

- What it does:
  - **Timeout salvage.** `_last_assistant_text_from_captured()` scans
    `result.ai_messages` backwards for the last assistant turn with real text.
    Found -> `COMPLETED` + `stop_reason="time_capped"` carrying the partial;
    not found -> `TIMED_OUT` exactly as before. Unlike the recursion salvage,
    which inspects only the final `AIMessage`, this skips trailing
    tool-call-only turns, because a wall-clock kill lands mid-tool-call almost
    every time. `content: None` is skipped explicitly:
    `message_content_to_text` falls through to `str(content)` and would
    otherwise salvage the literal `"None"`.
  - **`time_capped` stop reason.** Added to `SubagentStopReasonValue`,
    `SUBAGENT_STOP_REASON_VALUES` and `_STOP_REASON_LABELS`
    ("wall-clock timeout"); contract fixture bumped to **v3**. No change to
    `_RESULT_BEARING_STATUSES` is needed: a capped-but-usable run is already
    modelled as `completed` + a stop reason, so `format_subagent_result_message`
    renders `"Task Succeeded (capped: wall-clock timeout). Result: ..."` with no
    consumer changes.
  - **`RunDeadlineMiddleware`** (`run_limits:` config, disabled by default) is
    `TokenBudgetMiddleware` with a clock instead of a counter, installed
    immediately after it in the lead chain. Warns once at `warn_at_seconds`
    via the deferred `wrap_model_call` injection (so
    `AIMessage(tool_calls)` -> `ToolMessage` pairing survives), then at
    `wall_clock_seconds` strips `tool_calls`, appends a stop notice and stamps
    `stop_reason="time_capped"` on both `consume_stop_reason` and
    `runtime.context`. It never raises: the agent produces a final answer from
    work already done, so the user gets a partial deliverable rather than a
    dead thread.
  - Run start is stamped with `setdefault` and deliberately **not** cleared by
    `after_agent`. The worker's goal-continuation loop invokes the graph more
    than once per run; clearing it would restart the clock each time and the
    deadline could never be reached. There is a test for exactly this.
  - `delegation_ledger` names `timeout_seconds` as the knob to raise for a
    `time_capped` run instead of `max_turns / token_budget`.

- Known limit (documented, not fixed here): the middleware only runs between
  model calls, so a run wedged inside one very long tool call sails past the
  deadline until that call returns. Bounding that needs a check outside the
  graph, e.g. in `RunManager.update_run_progress`, which is the only place that
  sees live cumulative totals during a run.

- Delete-when: upstream adds a wall-clock run budget and a partial-result
  contract for timed-out subagents.
- Upstream status: clean PR candidate for both halves. The salvage in
  particular is a strict improvement with an in-repo precedent to cite.
- Sync 2026-09-11: the timeout salvage is re-expressed into upstream's rewritten `execute_async` (`asyncio.wait_for` + `except TimeoutError` on the persistent isolated loop; upstream still stamps a bare `TIMED_OUT` there and salvages only on the GraphRecursionError path). Both outcomes now carry upstream's `tool_receipts=result.snapshot_tool_receipts()`. `time_capped` in `status_contract.py`, `run_deadline_middleware.py`, `run_limits_config.py`, `delegation_ledger.py` auto-merged intact. The sync `execute()`/`_execute_in_isolated_loop` timeout path is unchanged (ours never touched it).
- Sync 2026-10-25: salvage re-expressed into upstream #7053's `asyncio.wait` timeout branch (no `TimeoutError` any more): in `run_with_timeout` the salvage runs when `execution_task not in done`, before upstream's `execution_task.cancel()` and `_supervise_background_execution`; COMPLETED + `time_capped` with partial text, else upstream's TIMED_OUT. `time_capped` is unioned with upstream #7355's `model_length_capped` (`subagents/status_contract.py`, `contracts/subagent_status_contract.json` stays v3 with five values, frontend `core/tasks/subtask-result.ts` and `types.ts` in the same order). `time_capped` joins `_GOAL_RUN_HARD_STOP_REASONS` (`runtime/runs/worker.py`): RunDeadline's start survives goal continuations, so a continuation after a wall-clock stop would hit the expired deadline at once (fleet: `run_limits.enabled: true`, 1200 s). That needs the value in `contracts/thread_goal_contract.json`, `contracts/scheduled_goal_notes_contract.json`, `app/scheduler/notification_text.py` (en-US, zh-CN), frontend `core/scheduled-tasks/goal-outcome.ts`, `components/workspace/goal-status-helpers.ts`, `goal-status.tsx`, `core/i18n/locales/{types,en-US,zh-CN}.ts` (`timeCapped`) and `tests/e2e/utils/raw-identifiers.ts`. Tests: `test_subagent_executor.py::TestCooperativeCancellation::test_timeout_salvage_runs_on_the_hard_timeout_branch` (no stream mocks; mutation-checked), `test_goal_worker.py::test_goal_worker_stands_down_after_run_hard_stop[time_capped]`.
- Sync 2026-11-21: the timeout salvage moved into upstream #8356's `_await_admitted_execution`, guarded to the async path (`timeout.status is TIMED_OUT`); the sync path keeps upstream's FAILED. `try_set_terminal` leaves a `completed` + `time_capped` result alone; upstream's new past-the-deadline check would have turned the salvage back into a timeout. `test_timeout_salvage_runs_on_the_hard_timeout_branch` patches `_aexecute_admitted`, because the clock now starts at admission, and upstream's admission-gap test streams no text. `time_capped` is added to `GOAL_RUN_HARD_STOP_REASONS` in `runtime/runs/schemas.py`, where upstream moved the set, so a deadline stop also stops queued input delivery and owned sandbox commands, as the other hard stops do. Both contracts, `notification_text.py` and the frontend keep `time_capped` next to upstream's `recursion_capped`. `todo_middleware` lists `time_capped` and `model_calls_capped` as run stops, and `run_deadline_middleware` writes each as a literal for upstream's stop-reason inventory test.
- Sync 2026-12-12: `time_capped` sits beside upstream #8934's `model_stream_interrupted` in `SubagentStopReasonValue`, the labels and `contracts/subagent_status_contract.json` (still version 3); the frontend's `SUBAGENT_STOP_REASON_VALUES` lists both in the contract's order.
- Sync 2026-12-29: upstream's subagents now spend the end of `max_turns` and of the time limit on a report (#9790, #9903) and ship the `time_capped` reason themselves, so the fork's copy of the reason is gone. The salvage stays for a model that ignores that notice: upstream's `test_ignoring_the_notice_still_times_out` expects the hand-over here.

## Patch #71

**Patch #71 - Dynamic subagent-type listing in the `task` tool description** (landed 2026-08-23 as 7a7a3a64 + d760d406 with "Patch #65" in the commit subjects; renumbered 2026-09-02 because #65 was assigned twice that day and #79 refers to the UI simplification as #65; #71 had never been assigned)

- Class: generic-upstreamable (completes the Codex-style dynamic
  agent_type_description pattern for the tool schema)
- Intent: the `task` tool docstring hardcoded only the built-in types
  (`general-purpose`, `bash`) and mentioned custom types only as "may be
  defined in config.yaml". The tool schema is the most proximate guidance at
  call time, so on deployments with `subagents.custom_agents` the lead called
  `general-purpose` even when a specialist matched the work better — measured
  on atlas-nicholas thread 446ee9ea (2026-08-23): with patch #64 active and
  three parallel audit dispatches firing correctly, ALL three still used
  `general-purpose` (which is `model: inherit`), so the entire "fleet" ran on
  the lead's local model instead of the configured per-role cloud models.
  `task_tool_with_dynamic_types(app_config)` now returns an assembly-time
  COPY of the task tool whose description lists the ACTUAL available types
  from the registry — built-ins with compact notes, customs with their
  sanitized first-line description and explicit model ("Runs on model
  glm-5.3." / "Uses your model." for inherit). Called from
  `get_available_tools` when subagent tools are bound: each SUBAGENT_TOOLS
  entry that IS the task tool is swapped for the dynamic copy (other entries
  pass through, preserving the SUBAGENT_TOOLS membership contract pinned by
  test_tool_deduplication). The shared singleton and its static docstring
  (pinned by the routing-policy contract tests) are never mutated — the
  first cut mutated `task_tool.description` in place and CI caught
  cross-test pollution. Custom descriptions are agent-editable, so they are
  reduced to a single whitespace-collapsed line with angle brackets
  neutralized and a 240-char cap (same injection class as the
  `<subagent_system>` render site). The delegation policy text, When-to-use
  / When-NOT-to-use / Costs sections, and Args guidance are preserved
  verbatim; the `subagent_type` arg guidance now says "Pick the specialist
  that matches the work". Delegation-posture framing (patch #64) is
  unchanged — this patch fixes TYPE routing, not the dispatch posture.
- Files: `backend/packages/harness/deerflow/tools/builtins/task_tool.py`,
  `backend/packages/harness/deerflow/tools/tools.py`,
  `backend/tests/test_subagent_routing_prompt.py`
- Tests: `test_dynamic_types_list_customs_with_models`,
  `test_dynamic_types_preserve_pinned_guidance_and_args`,
  `test_dynamic_types_without_registry_entries_returns_shared_tool` (plus
  the pre-existing
  `test_general_purpose_and_task_descriptions_match_routing_policy`, which
  pins the static docstring, and
  `test_tool_deduplication.py::test_subagent_async_only_tool_gets_sync_wrapper`,
  which pins the SUBAGENT_TOOLS membership contract)
- Delete-when: never (additive; upstreaming encouraged — natural completion
  of the dynamic agent_type_description pattern the system prompt already
  uses).
- Sync 2026-09-11: kept; upstream's `bind_task_tool` copies only the coroutine and `SUBAGENT_TOOLS` still holds the `task_tool` singleton, so the `is task_tool` swap still matches; now combined with upstream's batch tools (`batch_task`/`batch_status`/`cancel_batch`). The stale "Patch #65" header comment in `task_tool.py` was renamed to #71.
- Sync 2026-12-12: the dynamic description block follows upstream #9020's new `finally` body (view-pin heartbeat stopped, shared skill view released).

## Patch #64

**Patch #64 - Config-gated `subagents.delegation_posture` prompt framing
(conservative / parallel_first)**

- Class: fork-local (argus deployment shaping; upstream has no fleet concept)- Intent: the upstream routing guidance tells the lead "Subagents are
  optional. **Default to direct execution.**" in FOUR rendered surfaces
  (`<subagent_system>`, the `<critical_reminders>` delegation line, the
  `<thinking_style>` DELEGATION CHECK, and the `task` tool docstring). That
  framing is right when subagents run the same model as the lead, but on
  deployments with a specialist subagent fleet (per-role stronger cloud
  models — argus "Ultra" mode) it is actively wrong: the measured result was
  zero delegations on a 9m23s docs-audit run where the lead serially grepped
  and fetched what an architect+researcher pair would have done in parallel
  (atlas-nicholas threads c4948cb6 / 1e24d614, 2026-08-23). A SOUL.md team
  briefing could not outvote four prompt surfaces. This patch adds
  `subagents.delegation_posture: conservative | parallel_first` (default
  `conservative` = byte-identical upstream wording) and, when set to
  `parallel_first` with a per-response limit > 1, re-frames the three
  prompt-rendered surfaces to team dispatch: the section becomes "Subagent
  Team: Parallelize Independent Scopes" with a SCOPE SCAN replacing the
  DELEGATION CHECK, the critical reminder becomes "Parallel Team Dispatch",
  and the thinking-style line becomes a "TEAM SCAN". HARD LIMITS,
  parallel-dispatch hard vetoes, available-subagent rendering, and
  per-run totals are identical in both postures so prompt and enforcement
  never disagree. The `task` tool docstring stays conservative (static
  module-level docstring; a dynamic variant would need tool rebuild wiring —
  revisit only if parallel_first still under-delegates with the three
  prompt surfaces flipped).
- Files: `backend/packages/harness/deerflow/config/subagents_config.py`,
  `backend/packages/harness/deerflow/agents/lead_agent/prompt.py`,
  `backend/tests/test_subagent_routing_prompt.py`,
  `backend/tests/test_subagent_timeout_config.py`
- Tests: `test_parallel_first_posture_flips_default_to_team_dispatch`,
  `test_parallel_first_posture_keeps_limits_and_vetoes`,
  `test_parallel_first_posture_keeps_conservative_framing_at_limit_one`,
  `test_conservative_posture_is_the_untouched_upstream_text`,
  `test_parallel_first_reminder_and_thinking_flip`,
  `test_delegation_posture_defaults_to_conservative`,
  `test_delegation_posture_accepts_valid_values`,
  `test_delegation_posture_rejects_unknown_values` (plus the pre-existing
  routing contract tests, which pin the conservative default verbatim)
- Delete-when: never (config knob; the conservative default IS upstream
  behavior). Drop only if upstream grows its own posture/mode-aware
  delegation framing worth switching to.
- Sync 2026-09-11: kept; the `parallel_first` template also carries upstream's new "Act on ordinary `task` acceptance results" block and `{durable_batch_guidance}`, and honours upstream's `allowed_subagents` filter.

## Patch #65

**Patch #65 - Simplified shared workspace UI and serialized Telegram stage cleanup** (since 2026-10-25: sidebar navigation, running-title glyph and the Telegram stage lock; the chat UI half is dropped, see the Sync 2026-10-25 bullet)

- Class: argus-edit (deployment-specific navigation/UI plus a generic channel
  race fix)
- Intent (as landed; the header, token, export and context-badge parts below
  were dropped 2026-10-25): keep Atlas and Pythia's shared chat surface focused on conversation.
  The sidebar exposes Chats plus direct new-tab links to Chronos, the
  Akropolis Handbook, and Feature Requests; Agents and Scheduled Tasks remain
  reachable by direct route and their APIs are unchanged. The chat header
  keeps the compact context-window gauge and debug sandbox action, removes the
  token dropdown, Browser trigger, and per-thread schedule shortcut, makes
  Export icon-only, and uses the brain marker for a running document title.
  Per-message and subtask token totals are no longer rendered, while all
  telemetry collection/folding stays intact. The context badge stays hidden
  until a real percentage is available instead of showing an inert icon-only
  placeholder beside the other header actions. Separately, Telegram stage emoji
  operations for one chat now share an async lock covering send, tracked-state
  replacement, prior-message deletion, and final cleanup. MessageBus dispatch
  stays fire-and-forget, but simultaneous thinking/tool/writing tasks can no
  longer observe the same predecessor, delete it more than once, and orphan
  their own replacement.
- Files (since 2026-10-25):
  `frontend/src/components/workspace/workspace-nav-chat-list.tsx` (sidebar:
  Chats plus Chronos, Agora, Handbook, Feature Requests; revised by #79, #89,
  #116), `frontend/src/components/workspace/thread-title.tsx` (the brain glyph
  of #162's running marker), `backend/app/channels/_telegram_sender.py` (stage
  lock).
- Tests: `frontend/tests/e2e/sidebar.spec.ts`,
  `frontend/tests/e2e/argus-chat-header.spec.ts` (was
  `workspace-simplification.spec.ts`), `frontend/tests/e2e/ui-polish-mobile.spec.ts`
  (the mobile sidebar shows Chronos and Agents; listed under #79 until
  2026-10-25), `thread-title.test.ts`, and
  `backend/tests/test_telegram_send.py::test_concurrent_stage_changes_are_serialized_and_final_cleans_latest`.
- Delete-when: the sidebar part moves into deployment-owned frontend
  composition if DeerFlow gains supported nav slots. Drop the lock only if
  upstream replaces stage emojis with an atomic per-chat progress primitive or
  tracks and joins fire-and-forget stage tasks before final delivery.
- Upstream status: Telegram serialization is a generic bug-fix candidate; the
  navigation/header choices are Argus-specific.
- Sync 2026-09-23: upstream #5309's expandable generic tool details render only in the token-usage `step_debug` inline mode, which this patch's UI never reaches; `tests/e2e/tool-call-details.spec.ts` skips its three debug cases (the debug-off case still runs).
- Sync 2026-10-10: upstream's new chat-header scheduled-tasks button is shipped; it hides itself when the chat has no tasks. The sidebar still links Chronos. Upstream's new e2e `details share the browser panel and can reopen after drag collapse` (skill-usage.spec.ts) clicks the Browser trigger this patch removes, so it is skipped with a #65 reason, like the token-usage debug test.
- Sync 2026-10-25: UI half DROPPED (decision d9): the chat header, subtask cards, export and message steps are upstream's again. `chat-page.tsx` and the agent chat page restore `TokenUsageIndicator` (with `ContextUsageBadge` only when token usage is off), `BrowserTrigger`, `pendingUsageMessages` and `tokenUsageInlineMode`; `subtask-card.tsx` (token totals) and `export-trigger.tsx` (Export label) are upstream files again; `sidecar-panel.tsx` keeps only #67's `activeRunId`. The Browser panel frame push and the screenshot click in `message-group.tsx` and `message-list.tsx` are restored too: the unledgered fork commit 408b037d5 ("retire browser panel", 2026-08-16) had removed them, and with the Browser trigger back they are needed (`message-group.tsx` is zero diff, `message-list.tsx` keeps only #67). The "hide an empty context badge" carry (c6851f981, 2026-08-23, folded into this patch, never ledgered on its own) is dropped with `context-usage-badge.tsx` and its unit test back to upstream's gauge placeholder; the fleet runs `token_usage.enabled: true`, so the header shows the Tokens control and that badge does not render anyway. `frontend/src/AGENTS.md` is upstream's byte for byte; our context-badge, token-totals and sidebar paragraph is gone. Re-enabled or restored to upstream (zero diff): `tests/e2e/skill-usage.spec.ts` (the browser-panel case skipped since 2026-10-10), `tool-call-details.spec.ts` (three debug cases skipped since 2026-09-23), `agent-chat.spec.ts`, `browser-feature.spec.ts`, and `subtask-card.dom.test.tsx` ("1,000 Tokens"). `workspace-simplification.spec.ts` became `argus-chat-header.spec.ts`: it asserts the Argus controls (#38 "Live Desktop & Browser", #88's icon-only Internalize) next to upstream's Tokens control (with the context percentage), Browser trigger and Export. KEPT: the sidebar navigation and the running-title glyph (not in d9's list) and the Telegram stage lock (backend, untouched).
- Sync 2026-12-20: upstream #8315 replaced the hard-coded sidebar with a registry (`nav-registry.ts`) that users reorder and fold into More. The fork's entries move to `frontend/src/components/workspace/argus-nav-items.ts` (NEW): Apps (#167), Chronos (#116), Agora, Handbook and Feature requests, each gated by `argusEntries` in the nav gate context. `NavTarget` gains `external` (a new tab with `noopener`) and `action` kinds, which `workspace-nav-chat-list.tsx` renders in the menu and under More; Scheduled tasks and Capabilities gate through `isEnabled` (#116, #95). `nav-gate.ts` computes `externalScheduler`, `capabilityCenterEnabled` and `argusEntries`. Tests: `argus-workspace-nav.dom.test.tsx` (NEW); `nav-registry.test.ts` lists the fork's keys; `workspace-nav-chat-list.dom.test.tsx` is upstream's again. Upstream's new `tests/e2e/sidebar-customization.spec.ts` lists the fork's entries in its expected menus (11 rail buttons, not 7), runs at 1280x1000 so the longer list stays on screen for its pointer drags, and gives the Scheduled tasks case an external scheduler; `sidebar.spec.ts` checks the muted class on the external link, since registry entries draw a bare icon in the link's colour.

## Patch #61

**Patch #61 - WebUI `recursion_limit` 10000** (was "WebUI and server default `max_recursion_limit` bump to 10000")

- Class: generic-upstreamable
- Intent: LangGraph counts every middleware Pregel hop as a super-step (~17 hops
  per model turn with lead middlewares attached). A normal coding turn with ~59
  LLM calls hits the 1000 super-step ceiling and terminates with `GraphRecursionError`.
  Bumps WebUI client `recursion_limit` from 1000 to 10000 (submit and regenerate),
  providing ~580 LLM turns of headroom while loop detection and token budgets continue
  to catch real runaway loops. The Gateway clamp ceiling is stack config
  (`max_recursion_limit: 10000`).
- Files: `frontend/src/core/threads/hooks.ts` (EDITED: 1000 -> 10000 x2).
- Tests: none (two literals; the server clamp tests are upstream's).
- Delete-when: upstream raises the frontend `recursion_limit` to 10000 or counts turns instead of graph nodes.
- Upstream status: clean generic PR candidate.
- Sync 2026-10-25 (follow-up commit): THINNED to the frontend. The backend default edits are gone: `AppConfig.max_recursion_limit` and `services._DEFAULT_MAX_RECURSION_LIMIT` are upstream's 1000 again, and `config.example.yaml` and `test_gateway_services.py` are upstream's. The 22 atlas templates, pyrrhus and `projects/_template` set `max_recursion_limit: 10000`. Pythia's host `config.yaml` does not: until it sets it, its web runs (which send 10000) are clamped to 1000 with a WARNING per run.
- Sync 2026-11-21: `THREAD_RUN_RECURSION_LIMIT` stays 10000 over upstream's new 1000; `hitl-approval.dom.test.tsx` expects it.
- Sync 2026-12-29: RETIRED. Upstream budgets model turns (`lead_agent.max_turns`) and dropped the web client's `recursion_limit`; `hooks.ts` is upstream's again. A stack that sets `recursion_limit` or `max_recursion_limit` keeps that raw step limit and gets no turn budget (checked with the merged code on all 25 stack configs), so web runs follow the stack's `recursion_limit` instead of the client's 10000.

## Patch #62

**Patch #62 - Telegram voice notes transcribed via overlay Deepgram STT**

- Class: argus-additive
- Intent: Telegram `message.voice` updates matched no handler, so the webhook
  200'd and the note was dropped. Register `filters.VOICE`, download via the
  existing `get_file` path, and soft-import `argus_telegram_stt.transcribe_voice`
  (Argus overlay, Deepgram nova-3). Success publishes inbound **text only**
  (`[Voice note transcript]\n…`); missing overlay, download failure, or STT
  error replies in chat and does **not** start an agent turn. Not an overlay
  `@tool` — tools never see Telegram updates.
- Files: `backend/app/channels/telegram.py` (EDITED: VOICE handler +
  `_publish_inbound_from_update` helper), `backend/app/channels/AGENTS.md`
- Tests: `backend/tests/test_channels.py` (`TestTelegramInboundMessages`
  voice cases)
- Delete-when: upstream Telegram adapter accepts voice notes and exposes an
  equivalent STT hook, or Argus stops using Telegram voice.
- Upstream status: not upstreamable as-is (Argus overlay import).

## Patch #20

**Patch #20 - view_image: vision-describe for non-vision lead models**

- Class: argus-edit
- Intent: When the lead model is non-vision (glm-planner on glm-nw), route
  each viewed image through the first `supports_vision` config model
  (local-qwen) for a render-verification-focused TEXT description and inject
  that instead of the raw image, so render-and-verify / view_image work on
  non-vision leads instead of being silently dead. Vision leads keep the
  direct image inject; describe is best-effort (failure injects a placeholder,
  never aborts the turn); the sync `before_model` defers to the async path.
- Files: `backend/packages/harness/deerflow/agents/middlewares/view_image_middleware.py` (EDITED),
  `backend/packages/harness/deerflow/agents/lead_agent/agent.py` (EDITED, attach for non-vision leads)
- Tests: `backend/tests/test_view_image_middleware.py` (EDITED, +cases)
- Delete-when: upstream adds vision-model routing for non-vision leads, or
  every Argus lead model is vision-capable (then the branch is unused; verify
  before deleting).
- Upstream status: none.
- Sync 2026-09-11: re-expressed onto upstream's `wrap_model_call` design (cb24bc26 #5014 stops checkpointing base64 payloads, 3a6e681d #5306 reads active-sandbox images). `_describe_inputs` now reuses upstream's provenance-checked `_read_image_as_data_url`, so the replacement-sandbox/sha rules apply to the describe path too; the sync path sweeps stranded context and defers as before. DROPPED inside #20: the `legacy_base64` fallback for pre-#4138 checkpoints (upstream removed that read path; such images render as "file unavailable or changed"). Tests rewritten to the `ModelRequest` harness, +1 case (unreadable image -> placeholder). Carry is now additive only (103/0).
- Sync 2026-10-10: the describe path goes through upstream's async authorization and `_describe_inputs` takes the request, so it reads blob refs and request-bound host copies like the raw-image path (otherwise it always answered "file unavailable").
- Sync 2026-10-25: re-threaded onto upstream #6828/#6829's per-request image budget. `__init__` keeps upstream's `max_injected_images`/`max_injected_total_chars` and adds `vision_model_name`, `app_config`. `_describe_inputs(request)` now returns upstream's `_create_image_details_message(...)` (newest first, 4 images / 28 MiB, "Omitted viewed images: N", placeholders, plus #97's downscale); `_ainject_described` keeps every text block and replaces each `image_url` block with the vision model's description; `_describe_image` takes the data URL, and the description no longer repeats the file name (the bullet above it names the path). Tests: `test_describe_path_admits_and_downscales_like_the_raw_path`, new `test_describe_path_describes_only_admitted_images` (6 viewed, 4 described, "Omitted viewed images: 2.").
- Sync 2026-12-20: upstream #9167 resolves (and may rebind) the host copy through `_resolve_host_path_for_request` on the raw-image path; the describe path keeps the yes/no `_host_path_matches_request`. The tests' host-read allowance patches both.
- Sync 2026-12-29: upstream #9756 injects images only when a read succeeded in this turn. The describe path now takes that decision from upstream's `_image_injection_plan` instead of calling `_should_inject_image_message` itself; new test `test_failed_read_describes_nothing`.

## Patch #21/#24

**Patch #21/#24 - surface the channel sender into ToolRuntime.context**

- Class: argus-edit (carried inside commit 1be4c909, shared with #30 because
  both edit the same `_CONTEXT_CONFIGURABLE_KEYS` frozenset)
- Intent: #21 puts the channel sender identity into the manager's run_context
  (`_resolve_run_params` -> `run_context_identity`); #24 whitelists those keys
  through `_CONTEXT_CONFIGURABLE_KEYS` in `gateway/services.py` so they
  actually reach `ToolRuntime.context` instead of being dropped at the
  gateway. This is how a tool (Pythia `correct_minutes`) attributes an action
  to the requesting human. Partially subsumed already: `channel_user_id`
  became upstream-native in v2.0.0 and was dropped from the patch; the carried
  keys are `channel_name`/`channel_id`/`thread_ts`.
- Files: `backend/app/channels/manager.py` (EDITED),
  `backend/app/gateway/services.py` (EDITED, whitelist)
- Tests: covered inside `backend/tests/test_channels.py` (EDITED) and the #30
  suites (`test_playbook_fire.py`) which exercise the same whitelist.
- Delete-when: upstream surfaces the remaining sender keys into the run
  context natively (it already did `channel_user_id`; watch each sync for the
  rest), or upstream makes runtime-context key whitelisting configurable.
- Upstream status: subsumed-watch (one of four keys absorbed in v2.0.0).
- Sync 2026-09-11: upstream's `_resolve_run_params` now sets `run_context_identity["channel_name"]` natively (two of the four keys absorbed). Carried: `channel_id`/`thread_ts` in the manager plus the `services.py` whitelist for all four (upstream still whitelists none of them).
- Sync 2026-09-23: `channel_name` is removed from the general context-override allowlist. Upstream made it internal-only and context-only (`_CONTEXT_RUNTIME_ONLY_KEYS`) because it now selects the run interaction policy (a client claiming `github` would switch clarification off). Channel runs arrive over the internal channel, so `runtime.context["channel_name"]` (read by `argus_knowledge_tools`) is unchanged.

## Patch #22

**Patch #22 - Slack: thread-context for replies under non-agent posts**

- Class: argus-edit
- Intent: Pythia posts the minutes draft via a raw `chat.postMessage`, so that
  Slack thread has no DeerFlow thread; a reply like "assign Nicholas to
  speaker 2" otherwise starts a fresh agent thread with zero context.
  `SlackChannel.fetch_thread_context` pulls the thread's earlier messages via
  `conversations.replies` (excludes the current reply + bot acks, keeps bot
  posts since the draft IS the context); the manager new-thread branch
  prepends it to `msg.text`. Best-effort throughout (empty on any error,
  incl. missing_scope).
- Files: `backend/app/channels/slack.py` (EDITED),
  `backend/app/channels/manager.py` (EDITED)
- Tests: `backend/tests/test_channels.py` (EDITED, 5 new cases)
- Delete-when: the minutes draft is posted through the agent (creating a real
  DeerFlow thread), or upstream adds channel thread-history hydration.
- Upstream status: none.
- Sync 2026-09-11 (finding): the manager half had been DEAD since the 2026-08-15 reconcile. It sat on `if thread_id is None:` inside `_handle_chat_on_thread`, a branch that cannot run because `_handle_chat` always resolves a thread first. Re-wired as `_prepend_new_topic_context()` called from `_handle_chat`'s `created` branch, so the documented behaviour (Slack replies under non-agent posts start with the thread's context) is live again; treat that as a behaviour change on the next rollout. Still no manager-level test; the `SlackChannel.fetch_thread_context` tests pass.
- Sync 2026-10-25: re-read against upstream #6855 (`file_share` inbound) and #6742 (fail-closed `allowed_users`); no code change. `file_share` messages take the same path (eyes reaction, recorded ack, `event_ts` for this patch, cleanup on answer for #23). pythia's `channels.slack.allowed_users: []` still parses as unset (everyone allowed); only a list of blank entries (`[""]`) now denies everyone, and pythia has none.
- Patch #171 (2026-11-07): a bot message is labelled by its own name (`username`, then `bot_profile.name`, then "a bot"; whitespace collapsed, 80 characters at most) instead of a hard-coded "Pythia", so an Atlas persona or any other bot in the thread is named correctly; Pythia's own posts keep "Pythia" through their `bot_profile.name`.
- Patch #172 (2026-11-07): `fetch_thread_context` returns "" without a call unless the topic is a Slack ts (`^\d+\.\d+$`), so a new thread for a synthetic topic (`sched:<id>`, `hook:...`) no longer calls `conversations.replies` with that topic as `ts`.

## Patch #23

**Patch #23 - Slack: clean up the progress ack on completion**

- Carry-repair 2026-08-20: the 2026-08-15 rebase dropped the code half of this
  patch from slack.py while its carried tests survived; re-ported onto the
  current per-message web_client send path.

- Class: generic-upstreamable
- Intent: Upstream leaves the ":hourglass: Working on it..." reply and the
  :eyes: reaction in the thread forever, cluttering every turn. Record both in
  `self._acks` when the running reply is sent; delete the ack message and
  remove the reaction once the real answer posts (inside `post_message`, via
  the same per-message client). Best-effort; the ack entry is consumed so a
  later turn never double-clears.
- Files: `backend/app/channels/slack.py` (EDITED)
- Tests: `backend/tests/test_channels.py` (EDITED, +cases)
- Delete-when: upstream replaces or removes its own progress ack on
  completion.
- Upstream status: none (PR candidate per FORK-REVIEW).

## Patch coalesce

**Patch (unnumbered) - channels: coalesce split-paste messages**

- Class: argus-additive (strong upstream-PR candidate: the lost-message race
  hits any Telegram deployment)
- Intent: Telegram chunks a long paste into several InboundMessages within
  ~1s; the dispatch loop spawned a task per message, same-thread turns raced,
  and the 2nd+ hit 409 "thread busy" (runs use `multitask_strategy="reject"`;
  the runtime doesn't implement `enqueue`) and were silently LOST. New
  `MessageCoalescer` debounces CHAT messages per conversation
  (`DEFAULT_COALESCE_WINDOW=0.8s`) and dispatches the burst as ONE combined
  turn; commands bypass it; `coalesce_window<=0` restores the legacy immediate
  path; `stop()` flushes buffered bursts. Window configurable via
  `channels.coalesce_window`. (Pre-v2 this lived as item 4 of the old #10
  mega-section; it is its own logical patch now.)
- Files: `backend/app/channels/_coalesce.py` (NEW),
  `backend/app/channels/manager.py` (EDITED),
  `backend/app/channels/service.py` (EDITED, config forward)
- Tests: `backend/tests/test_message_coalesce.py` (NEW),
  `backend/tests/test_channels.py` (EDITED; 3 pre-coalescing thread-reuse
  tests pinned to `coalesce_window=0`)
- Delete-when: upstream ships message coalescing/debounce on the channel bus,
  or the runtime implements `multitask_strategy="enqueue"` so a burst queues
  instead of being rejected (then re-evaluate whether combining is still
  wanted for answer quality).
- Upstream status: none (PR candidate).
- Sync 2026-09-11: upstream's new `test_trace_entry_points.py::test_inbound_messages_are_handled_under_distinct_trace_scopes` publishes two inbound messages to one chat and waits for two handled units of work, which split-paste coalescing merges into one. The test now constructs the manager with `coalesce_window=0`, as `test_channels.py`, `test_channel_intake_backpressure.py`, `test_github_dispatcher.py`, `test_multi_pod_inbound_dedupe.py` and `test_github_token_plumbing.py` already do.
- Sync 2026-10-25: re-expressed onto upstream #7104's inbound idempotency and run admission. `combine_messages` uses `dataclasses.replace(head, text=, files=)`: the old fresh `InboundMessage` dropped `connection_id`, `owner_user_id`, `workspace_id`, `unattended`, `report_url`, `agent_name`, `memory_mode`, `allowed_tools` and `dedupe_claimed` (#52's note that the coalesce path drops the unattended flag was this). Bursts run through `ChannelManager._dispatch_coalesced(combined, parts)` (`MessageCoalescer(..., pass_parts=True)`): a fresh trace and run-admission scope, worker-equivalent cancel and error handling, and `_coalesced_dedupe_keys` (head key to the other parts' keys) so every release site (`_release_inbound_dedupe_key`: busy, stale pin, generic error, stream error, cancellation) releases all parts and an admitted run keeps them all. Upstream's `cleanup_inbound_files` in the worker `finally` would delete a buffered part's staged files before the merged turn ingested them, so the worker skips cleanup for a coalesced message (the merged turn's `_handle_message` cleans every part). `stop()` no longer awaits a buffered burst inline before the grace period: `MessageCoalescer.flush_nowait()` starts bursts as tracked tasks that share upstream's `shutdown_grace_period_seconds` (default 3 s) with the workers and are cancelled with them; messages drained after admission closed are handled inline. Tests: `test_message_coalesce.py` +6 (keys kept on an admitted run, released before admission and on busy, stop cancels an in-flight burst and gives the keys back, attachments kept until ingestion, head fields kept). Upstream harnesses that equate `join_inbound()` with "handled" are pinned to `coalesce_window=0` (`TestDedupeKeySurvivesAdmittedRun._manager`, `test_channel_inbound_idempotency._manager`).
- Sync 2026-12-12: upstream's new PostgreSQL-only `test_github_dispatcher.py::test_signed_redelivery_on_a_peer_dispatches_each_agent_only_once` (#9094) builds `ChannelService` replicas and reads `_handle_message` after `join_inbound()`; its config pins `coalesce_window: 0`. It skips without `TEST_POSTGRES_URI`, so only CI caught it. Upstream PR candidate stays (next to `ChannelRunPolicy.buffer_followups_on_busy`).

## Patch #30

**Patch #30 - scheduled-playbook fire endpoint + per-job agent & memory policy**

- Carry-repair 2026-08-20: the memory-injection half of the policy
  (`memory: off` suppresses injection) was disconnected when
  DynamicContextMiddleware grew the split reminder/memory message shape;
  re-wired via `effective_memory_mode(runtime)` at the first-turn injection
  site. Write-path gating had survived in write_policy.py.

- Class: argus-additive (new router + policy module; small edits at named
  seams)
- Intent: `POST /api/playbooks/<schedule_id>/fire`: a reconciled Chronos
  `channel_notify` job fires here; the endpoint reads
  `config/atlas-playbooks/<id>.md`, expands dates, discovers the citizen chat
  from the channel store, and publishes a synthetic InboundMessage (riding the
  #14 pipeline). The message carries a per-job agent (`agent_name`, resolved
  AHEAD of the channel's pinned agent in `_resolve_run_params`) and a per-job
  memory policy (`unattended=True` + `memory_mode` off|read-only|read-write,
  default read-only for unattended turns) enforced in BOTH memory-write paths
  (`MemoryMiddleware.after_agent` AND the summarization `memory_flush_hook`)
  plus injection suppression for `memory: off` in DynamicContextMiddleware.
  Internal-token guarded (the global token Chronos already holds); CSRF
  exempts valid-internal-token POSTs. Replaces the retired host-side
  `atlas-briefing.py` + systemd timers. Commit 3cc5491e is bookkeeping for
  this patch: two blocking_io test mocks updated to the changed
  DynamicContextMiddleware signatures.
- Files: `backend/app/gateway/routers/playbooks.py` (NEW),
  `backend/packages/harness/deerflow/agents/memory/write_policy.py` (NEW),
  `backend/app/gateway/app.py` (EDITED, router registration),
  `backend/app/gateway/csrf_middleware.py` (EDITED, internal-token exemption),
  `backend/app/gateway/services.py` (EDITED, whitelist keys, shared with #21/#24),
  `backend/app/channels/message_bus.py` (EDITED, InboundMessage fields),
  `backend/app/channels/manager.py` (EDITED, `_resolve_run_params`),
  `backend/packages/harness/deerflow/agents/middlewares/memory_middleware.py` (EDITED),
  `backend/packages/harness/deerflow/agents/memory/summarization_hook.py` (EDITED),
  `backend/packages/harness/deerflow/agents/middlewares/dynamic_context_middleware.py` (EDITED)
- Tests: `backend/tests/test_playbook_fire.py` (NEW),
  `backend/tests/test_per_job_memory.py` (NEW),
  `backend/tests/test_csrf_middleware.py` (EDITED),
  `backend/tests/test_channels.py` (EDITED),
  `backend/tests/blocking_io/test_dynamic_context_middleware.py` (EDITED, 3cc5491e)
- Delete-when: never - core product behavior (Chronos scheduled playbooks are
  the citizens' scheduling surface). Re-express if upstream grows first-class
  scheduled-turn / per-message-agent / per-turn-memory-policy mechanisms;
  surfaces to watch: `manager._resolve_run_params`, the
  `_CONTEXT_CONFIGURABLE_KEYS` whitelist, and the two memory-write paths.
- Upstream status: none.
- Sync 2026-10-25: `dynamic_context_middleware.py` keeps both sides' imports (`effective_memory_mode`; upstream #7051's `insert_after_leading_system_messages`, `redact_text`) and upstream's `_pii_redaction_config` next to our `inject_memory` kwarg; the diff against upstream is only this patch's import, kwarg and call site.
- Sync 2026-09-11: `msg.agent_name` now feeds upstream's `explicit_agent_choice` path (`_apply_explicit_agent_choice`), so a playbook's agent is SET in all three Gateway carriers and outranks the metadata override, the new `/agent` thread pin and every session layer for that fire only (the documented precedence). Router, CSRF exemption, memory-policy seams unchanged; `effective_memory_mode` still sits at the first-turn injection site, which upstream e59ee482 (#4667) now targets at the latest user message (verified).
- Sync 2026-10-10: the playbook `msg.agent_name` override moved into upstream's shared `_resolve_message_assistant_id()`, ahead of the metadata override, so the run path and the new `/model` status reply resolve the same agent. The fire endpoint awaits the now-async channel store (`await service.store.list_entries`), without which every Chronos fire would have failed.

## Patch #31/#32

**Patch #31/#32 - stay silent on contentless unattended turns**

- Class: argus-edit
- Intent: A scheduled (unattended) playbook fire with nothing to report must
  not post "(No response from agent)" (#31) or a lone filler token like "."
  that a model emits when told to produce no output (#32) to the citizen's
  chat every cron tick. `_is_trivial_unattended_text` (empty/whitespace, or
  <=3 chars with no alphanumeric) collapses such a response to empty and both
  delivery guards (non-streaming + streaming finally) suppress delivery on the
  unattended path only; the streaming path also suppresses intermediate stage
  emojis. Interactive turns and real errors are untouched (the streaming guard
  uses a `suppress_final` flag, not a bare return inside `finally`).
- Files: `backend/app/channels/manager.py` (EDITED, both delivery guards)
- Tests: `backend/tests/test_unattended_silence.py` (NEW, 19 cases; imports
  the predicate in isolation)
- Delete-when: never while unattended playbook turns post to chat - this is
  the wire-level backstop for the "produce no output when nothing to do"
  playbook convention. Re-express if upstream refactors the manager delivery
  guards or grows a suppress-empty-scheduled-output notion. Surface:
  `manager.py` final-dispatch guards.
- Upstream status: none.

## Patch #33

**Patch #33 - sandbox network-DNS mode (`container_network`; legacy `sandbox.network: <name>`)**

- Class: generic-upstreamable (real fix for rootless-Podman deployments; on
  Argus it is also mandatory, the socket proxy refuses `PortBindings`).
- Intent: sandboxes join the stack's container network and the gateway reaches
  them by container DNS name on the container's own port 8080; NO host port
  is published, so there is no port allocation, no "port already allocated"
  retry loop and no rootless-Podman port-bind race (the original #26 symptom:
  per-thread sandboxes colliding on 8080/8081/8082, stuck in Created, wedging
  runs). create/discover/list_running/destroy are all network-aware; orphan
  adoption gets a usable DNS URL instead of `""`. Unset keeps upstream's
  host-publish path byte for byte.
- Sync 2026-09-11 (re-expressed onto upstream's rebuilt `local_backend.py`,
  #4986/#5152/#5163): upstream's `network` config key is now the egress-policy
  object (`mode: open|isolated|allowlist`), so the network NAME moved to a new
  `SandboxConfig.container_network`; a `model_validator(mode="before")` maps
  the legacy string form `network: <name>` (what every stack config and the
  socket-proxy policy read) onto it, so no stack config changes. The backend
  takes a `container_network` kwarg and, in open mode only, starts sandboxes
  through upstream's own `network_override=`/`publish_port=False` plumbing
  with upstream's identity labels; `_sandbox_url()` builds the DNS URL;
  discover/list_running accept an unpublished port instead of marking the
  sandbox `requires_replacement`; destroy releases no port. Restricted modes
  plus `container_network` raise at construction. An unlabelled pre-sync
  sandbox is a legacy open sandbox to upstream's `_persisted_sandbox_mode`, so
  running threads survive the rollout.
- Files: `backend/packages/harness/deerflow/config/sandbox_config.py`
  (`container_network`, legacy mapping),
  `backend/packages/harness/deerflow/community/aio_sandbox/aio_sandbox_provider.py`
  (`_load_config`/`_create_backend` forwarding),
  `backend/packages/harness/deerflow/community/aio_sandbox/local_backend.py`
  (constructor, `_sandbox_url`, create/discover/list_running/destroy branches),
  `config.example.yaml` (comment on the legacy form).
- Tests: `backend/tests/test_aio_sandbox_local_backend.py` (6 cases under
  "[argus] patch #33"), `backend/tests/test_aio_sandbox_provider.py` (3),
  `backend/tests/test_sandbox_orphan_reconciliation.py` (1).
- Delete-when: upstream's open mode gains a first-class no-publish/DNS option
  (`DEER_FLOW_SANDBOX_NETWORK` exists upstream since #5152 but still publishes
  a host port), or upstream's sandbox backend abstraction gains one.
- Upstream status: none (PR candidate: "open mode: reach sandboxes by
  container DNS when a network is given, publish no port").
- Sync 2026-12-12: the DNS-mode create branch stays first and returns early, ahead of upstream #8924's uncertain-start reconcile (keyed on host ports, which DNS mode never allocates); `discover`'s non-DNS branch reads upstream's Apple snapshot in place of the deleted `_get_container_port`.

## Patch #34

**Patch #34 - suppress narrated-silence announcements on unattended turns**

- Class: argus-edit
- Intent: #31/#32 handled empty and filler responses; the next escalation is a
  model narrating the decision ("No meetings in the window. Staying silent.")
  which the hourly meeting-prep poll posted to Telegram every tick.
  `_is_trivial_unattended_text` gains a third clause: a SHORT (<=120 char),
  phrasing-anchored nothing-to-report/staying-silent announcement is treated
  as empty. Deliberately tight (length-capped + pattern-anchored) so a genuine
  brief that mentions a meeting or the word "silent", or a longer digest
  opening "No meetings, but ...", survives. Unattended path only. The filter
  is the backstop, not the prompt.
- Files: `backend/app/channels/manager.py` (EDITED)
- Tests: `backend/tests/test_unattended_silence.py` (EDITED: +12 announcement
  cases that must blank, +4 real-brief cases that must survive)
- Delete-when: same family as #31/#32 (falls with them); additionally
  droppable if the lead model reliably stops narrating silence (model bump,
  verified over a canary window of scheduled polls).
- Upstream status: none.

## Patch #36

**Patch #36 - surface `(No response from agent)` on a blank final turn**

- Class: argus-edit
- Intent: local-qwen can end an interactive turn with empty final content
  while the last streamed partial is whitespace-only ("\n\n"); that whitespace
  is truthy, both delivery guards missed it, `to_telegram_html("")` produced
  zero chunks, and the reply silently vanished (bot went "working" -> nothing;
  observed 5 runs/2 days on atlas-nicholas). New `_is_blank_text()` (empty /
  whitespace-only / <=3-char non-alphanumeric filler) used on BOTH delivery
  paths so a blank final surfaces the visible marker instead of disappearing.
  It is the interactive-safe SUBSET of `_is_trivial_unattended_text` (omits
  the #34 announcement clause: "Nothing to report" is a real answer when
  attended); the unattended predicate composes it, #31/#32/#34 behavior
  unchanged. Visibility fix only; #37 is the root-cause retry.
- Files: `backend/app/channels/manager.py` (EDITED)
- Tests: `backend/tests/test_unattended_silence.py` (EDITED: +TestIsBlankText,
  +TestUnattendedStillCollapsesAnnouncements)
- Delete-when: upstream delivery guards handle blank/filler final text on
  channels, or the blank-final failure mode is conclusively gone (model bump +
  #37 metrics) AND we accept losing the visible marker as defense-in-depth.
- Upstream status: none.

## Patch #37

**Patch #37 - retry a blank final model turn + web display guard**

- Class: argus-edit (new middleware travels free; the edits are the pagination
  guard and wiring)
- Intent: #36 made blank finals visible; this fixes them. (1)
  `EmptyFinalRetryMiddleware` re-invokes the model ONCE when a FINAL turn is
  blank (AIMessage, no tool_calls, blank/filler content); a blank turn WITH
  tool_calls is a normal intermediate step and is left alone; bounded to one
  retry, registered before LoopDetection. (2) Web display guard
  `mark_blank_final_ai_messages()` in gateway pagination substitutes the
  marker for a blank last-ai-message-per-run on the thread-messages reload
  path, so the web UI never renders an empty answer even when a blank slips
  through. `is_blank_text` moved to `deerflow.utils.messages` (harness layer)
  so app and harness share it without a boundary violation
  (test_harness_boundary.py enforced); `manager.py` re-exports it.
- Files: `backend/packages/harness/deerflow/agents/middlewares/empty_final_retry_middleware.py` (NEW),
  `backend/packages/harness/deerflow/utils/messages.py` (EDITED upstream file, `is_blank_text`),
  `backend/app/gateway/pagination.py` (EDITED),
  `backend/app/gateway/routers/thread_runs.py` (EDITED),
  `backend/app/channels/manager.py` (EDITED, re-export/compose),
  `backend/packages/harness/deerflow/agents/lead_agent/agent.py` (EDITED, registration),
  `backend/CLAUDE.md` (EDITED, note)
- Tests: `backend/tests/test_empty_final_retry.py` (NEW: is_blank_text shapes,
  web-guard scoping, retry-once/no-loop/no-retry-on-tool-calls, sync+async)
- Delete-when: the middleware: upstream treats a filler-only final (`.`,
  `...`) as empty, or the lead models stop emitting filler finals (the
  empty-final half retired 2026-10-25 onto upstream #5080); its registration
  re-expresses via #3809 when shipped. The web guard: upstream pagination
  guards blank finals on the read path.
- Upstream status: none (wiring: subsumed-watch on #3809).
- Sync 2026-10-25: THINNED onto upstream #5080 (model-boundary empty-response retry, in the base since 2026-09-23). `EmptyFinalRetryMiddleware` retries only a filler-only final (`is_blank_text` true but upstream's `has_visible_content` true: `.`, `...`, `…`), once, on attended runs only; truly empty or whitespace finals are left to upstream's per-run retry, so one blank is sampled at most twice (was up to four). `_is_blank_final` is now `_is_filler_final`; `is_blank_text` is unchanged (#31/#32/#36 and pagination use it), and the pagination web guard stays (unattended web-chat runs can now end blank by design, #44). An empty forced-stop synthesis never reaches upstream's retry, so #98 retries it itself. Tests: `test_empty_final_retry.py` (filler vs empty classification, filler retried once, empty left to upstream, unattended never). Stale comment left for the owner of `lead_agent/agent.py`: the #37/#98 registration comment still says the middleware retries "a blank FINAL turn (no content, no tool_calls)" and that "a blank synthesis gets that retry".

## Patch #38

**Patch #38 - per-thread debug-sandbox link (#38a backend, #38b frontend)**

- Class: argus-additive (new endpoint body, new component; small edits at
  upstream touchpoints)
- Intent: A "Debug" button in both chat headers opens THAT thread's AIO
  sandbox UI (terminal/code-server/VNC/jupyter) so an operator can inspect the
  very container that ran the thread's sandbox tools. #38a:
  `POST /api/threads/{id}/debug-sandbox` acquires (or re-acquires, files
  rehydrated, OS state not) the thread's sandbox and returns
  `{hash, url: "/debug-sandbox/<hash>/"}`; guarded by
  `@require_permission("threads","read",owner_check=True,require_existing=True)`
  (auth boundary inherited, no new network exposure); 409 for non-container
  providers, 502 on acquire failure. #38b: `DebugSandboxTrigger` awaits
  acquire THEN `window.open` (popup-blocker + proxy-502-race safe); hides in
  welcome mode and after a 409. NOTE: the matching nginx
  `/debug-sandbox/<hash>/` reverse-proxy location is an argus-infra overlay
  (`config/nginx/nginx.conf`), NOT in this fork; applying it needs a
  per-project nginx restart, not just reload.
- Files: `backend/app/gateway/routers/threads.py` (EDITED, +80),
  `frontend/src/components/workspace/debug-sandbox-trigger.tsx` (NEW),
  `frontend/src/core/threads/api.ts` (EDITED, `acquireDebugSandbox`),
  `frontend/src/app/workspace/agents/[agent_name]/chats/[thread_id]/page.tsx` (EDITED),
  `frontend/src/app/workspace/chats/[thread_id]/page.tsx` (EDITED),
  `frontend/src/core/i18n/locales/{en-US,zh-CN,types}.ts` (EDITED)
- Tests: `backend/tests/test_threads_debug_sandbox.py` (NEW, 5 cases),
  `frontend/tests/unit/core/threads/api.test.ts` (EDITED, +3)
- Delete-when: never - core Argus operator tooling (pairs with the
  argus-infra nginx overlay and the deterministic `sha256(thread_id)[:8]`
  container naming). Re-express if upstream refactors `routers/threads.py` or
  the chat-header component layout; could be offered upstream as a generic
  feature if the sandbox-provider id gating is generalized.
- Upstream status: none.
- Sync 2026-09-11: kept. A duplicate definition of `_CONTAINER_SANDBOX_ID_RE`/`_is_container_sandbox_id` that our carry had accumulated was removed; `_is_pin_metadata_patch` dropped (upstream replaced it with `_is_organization_metadata_patch`, no references left).
- Sync 2026-10-25: `DebugSandboxTrigger` (#38b) re-applied on both chat headers, after upstream's Browser trigger (back since #65's UI half was dropped). Test: `frontend/tests/e2e/argus-chat-header.spec.ts` asserts the "Live Desktop & Browser" control.

## Patch #39

**Patch #39 - bound the checkpointer pool (elastic 1..4, idle-shrink)**

- Class: generic-upstreamable
- Status note: merged to `argus` as `f37b8292` (PR #4 squash-merge of branch
  `argus-patch-39-pool-bounds`; the pre-merge commit was `348739fc`). This
  line was stale until patch #40's PR: the d8ef0d13 ledger rebuild was
  authored against 2df36c99, before the merge landed.
- Intent: psycopg_pool's default is a fixed pool (max_size falls back to
  min_size=4), so every uvicorn worker permanently held 4 idle Postgres
  connections; with 2 workers per gateway and one gateway per project stack,
  the idle floor alone exhausted the shared server's max_connections on
  2026-07-01 ("FATAL: sorry, too many clients already"). Keep the per-worker
  ceiling (4) but make the pool elastic: min_size=1, grow under load, shrink
  after max_idle=300s; env-overridable via `DEERFLOW_CHECKPOINTER_POOL_MIN` /
  `_MAX` / `_MAX_IDLE`. Keepalive kwargs and check_connection wiring
  unchanged.
- Files: `backend/packages/harness/deerflow/runtime/checkpointer/async_provider.py` (EDITED, +16 in `_build_postgres_pool`)
- Tests: `backend/tests/test_checkpointer_pool_bounds.py` (NEW: defaults, env
  overrides, keepalive/check wiring; psycopg faked via sys.modules)
- Delete-when: upstream `langgraph-checkpoint-postgres` accepts pool kwargs
  passthrough, or bytedance accepts a checkpointer pool config knob; then the
  bounds move to config and the code patch drops.
- Upstream status: none (fork PR #4; both upstream candidates named above).

## Patch #40

**Patch #40 - Telegram send-path extraction to `_telegram_sender.py` (merge-tax reduction)**

- Carry-repair 2026-08-20: the 2026-08-15 rebase applied this patch as a stale
  file snapshot, silently reverting upstream telegram evolution the graft had
  already absorbed (#4392 inbound attachments, #4387 rich messages, #4800
  bounded intake, #4816 threadsafe shutdown drain). telegram.py was rebuilt as
  upstream + the argus grafts with the three shims re-extracted on top; the
  superseded upstream send/stream/rich helpers stay verbatim-but-unreachable,
  and TestTelegramStreaming now pins those fenced copies explicitly (the live
  argus path is locked by tests/test_telegram_send.py).

- Class: argus-edit (refactor of #9-chain's telegram.py half; net NEGATIVE
  carry - telegram.py drops from 574 to 251 changed lines vs v2.0.0, and
  `app/channels/` app-code carry from 1099 to 776)
- Intent: telegram.py was the fork's dominant merge tax (FORK-REVIEW lever
  #1). Zero behavior change (the pre-existing suite, unmodified, is the
  proof): the argus send path - stage-emoji indicator (show/promote/clear),
  HTML chunked sends with retry + plain-text fallback - moves verbatim into
  argus-owned `_telegram_sender.py` as channel-first free functions; ALL
  mutable state stays on the channel instance (`init_state(channel, config)`
  called from `__init__`) because tests read/patch `ch._working_msg` & friends
  directly, and telegram.py keeps three bound-method shims (`send`,
  `_send_running_reply`, `_send_running_reply_safe`) because tests and the
  receive path override/dispatch per instance (`_send_running_reply_safe` goes
  through `self._send_running_reply`, never the module function). Upstream
  v2.0.0's superseded edit-in-place stream helpers (`_send_stream_update` ..
  `_split_message`, their module constants, `_monotonic`, and the
  `_stream_messages` init) are RESTORED byte-identical but unreachable -
  `send()` never routes to them - so upstream churn in those regions merges
  clean instead of modify/delete-conflicting on every sync. Numbering note:
  inline `[argus patch #10]` comments inside the moved bodies are historical
  labels for the #9-chain stage-emoji work; left verbatim on purpose.
- Files: `backend/app/channels/_telegram_sender.py` (NEW),
  `backend/app/channels/telegram.py` (EDITED - shrunk; residual argus content
  is the #17 welcome/lock, the #28 webhook mode, the three #40 shims +
  `init_state` call, and the `_log_future_error` static override noted below)
- Tests: `backend/tests/test_telegram_sender_seam.py` (NEW - delegation +
  contract locks so a naive future merge that resurrects upstream's send body
  fails loudly); behavior proof is the UNTOUCHED existing suite
  (`test_telegram_send.py`, `test_channels.py` Telegram classes,
  `test_telegram_channel_connections.py`).
- Delete-when: with #9-chain (this module hosts its telegram-side behavior).
  If #9-chain is upstreamed or re-expressed behind an upstream extension
  point, `_telegram_sender.py` goes with it and telegram.py returns to
  vanilla + #17/#28.
- Upstream status: n/a (fork-internal restructuring).
- Follow-up candidate (NOT in #40, would change log wording): telegram.py's
  static `_log_future_error` shadows the base-class method upstream v2.0.0
  already provides; deleting the override would shave ~9 more carried lines
  but is a real (if tiny) behavior delta - out of scope for a zero-behavior
  patch.
- Sync 2026-10-10: `chunk_html` measures chunks in UTF-16 code units (Telegram's unit): a chunk wider than the limit is split again at a proportionally smaller character limit. Upstream's `test_send_splits_an_emoji_heavy_final_reply_into_sendable_chunks` covers it.
- Sync 2026-10-25: upstream #6791 (deleted reply targets in private chats) landed only in upstream's fenced send code, so it is ported by hand into `_telegram_sender.send_one`: `allow_sending_without_reply=True` for private chats (`chat_id > 0`) when replying to the bot's previous message; groups stay strict. The running reply needs no port: the stage emoji is sent without a reply target (its docstring says so; the reaction fallback has no such flag). The fence is untouched. `test_telegram_deleted_reply.py` (new upstream file): the three preview tests target the fenced copies (`_upstream_send_superseded`, `_upstream_send_running_reply_superseded`), plus four live-path tests (a private reply survives a deleted target, a group stays strict, the stage emoji is independent of the inbound message in both chat types); the live private test fails without the port. `channels/AGENTS.md` now warns that upstream's edit-in-place and Rich helpers in `telegram.py` are unreachable, so upstream send fixes must be ported into the sender. Sync checklist: diff upstream's `telegram.py` send paths against `_telegram_sender.py` every sync.
- Sync 2026-11-21: two upstream send fixes landed only in the fenced code and are ported into `_telegram_sender.py`: #7654 (`send_one` returns the message id and `send` calls `channel._remember_reply_thread`, so a reply to the bot in a group stays on its thread; a no-op in private chats) and #7990 (`channel._outbound_retry_delay` in place of `2**attempt`, so a flood wait is honoured up to the channel's cap). #8056 (photo as document) and #7591 are live already. `channels/AGENTS.md` is upstream's rewrite plus two fork bullets. Upstream's new `test_telegram_reply_threads.py` and `test_telegram_send_retry_after.py` exercise the fenced copy where they assume edit-in-place.
- Sync 2026-12-12: upstream changed `telegram.py` only in the binding handlers and `/start` (#9039 atomic confirmation, #8942 `binding_attempt_id`), which are live code; no send path changed, so nothing was ported into `_telegram_sender.py`.
- Sync 2026-12-29: upstream #9602 (an answer newer than the last snapshot is delivered when the stream ends) and #9633 (no attachments from a rejected `present_files`) are ported into the Telegram branch of `ChannelManager._handle_streaming_chat`, which leaves the loop before upstream's own tracking. Tests in `test_channel_telegram_stream_end.py`.

## Patch #43

**Patch #43 - per-run allowed-tools from schedule frontmatter**

- Class: argus-additive (extends the #30 fire endpoint and tool policy; small
  edits at named seams)
- Intent: A self-contained schedule (all instructions in the prompt body) no
  longer needs a corresponding skill file purely to declare `allowed-tools`.
  The schedule's YAML frontmatter may now carry an `allowed-tools` list (same
  format as skills). At fire time, the reconciler passes it through Chronos
  job metadata; the gateway forwards it on `InboundMessage.allowed_tools`; the
  channel manager seeds it into `run_context["allowed_tools"]`; `_make_lead_agent`
  reads it from the runtime config and passes it as `extra_allowed` to
  `filter_tools_by_skill_allowed_tools`, which unions it with the skill-based
  whitelist. If no skill declares allowed-tools, the schedule's list becomes the
  sole whitelist; if skills do declare, the two sets are unioned. A schedule
  without `allowed-tools` is byte-for-byte unchanged (legacy behavior).
- Files: `backend/app/channels/message_bus.py` (EDITED, +field),
  `backend/app/gateway/routers/playbooks.py` (EDITED, +request field, +forward),
  `backend/app/channels/manager.py` (EDITED, +run_context),
  `backend/app/gateway/services.py` (EDITED, +whitelist key, shared with #21/#24/#30),
  `backend/packages/harness/deerflow/tools/agent_tool_policy.py` (fork-owned
  since 2026-10-25, `extra_allowed`; was `skills/tool_policy.py`),
  `backend/packages/harness/deerflow/agents/lead_agent/agent.py` (EDITED, +read + pass)
- Tests: `backend/tests/test_playbook_fire.py` (EDITED, +2 cases:
  allowed_tools flow-through, default-None),
  `backend/tests/test_tool_policy_agent_source.py` (schedule union)
- Delete-when: upstream grows a per-run tool-whitelist mechanism (e.g. a
  configurable tool filter on the run request), or the schedule system is
  re-expressed with a native scheduling API that carries tool constraints.
- Upstream status: none (argus-additive; the tool_policy param has a clean
  default and is upstreamable as a generic extension).

---
- Sync 2026-09-11: kept, now next to upstream's `allowed_subagents` filter and the hard-deny `subagent_enabled` block.
- Sync 2026-10-25: upstream #6935 deleted `skills/tool_policy.py`, so the skill-filter `extra_allowed` path (the union with skill allowed-tools described above) is gone. The schedule list now unions only with the agent's `allowed_tools` in `filter_tools_by_agent_allowed_tools` (`tools/agent_tool_policy.py`, #53) and applies whatever `tool_policy.source` says; on an unrestricted agent it is the whole tool set, as before on the fleet. Stale comments left for their owners: `manager._resolve_run_params` and `message_bus.py` still say the list is "merged with skill allowed-tools by filter_tools_by_skill_allowed_tools".

## Patch #44

**Patch #44 - Unattended silence: no blank-final retry, wider narration backstop, no token logging** (record back-filled 2026-09-02; landed 2026-07-20 as 8a256f7d, fork PR #8; re-applied 2026-08-15)

- Class: argus-edit (of #37 and #34, and since 2026-10-25 of upstream's empty-response recovery) + a logging pin in the gateway bootstrap (dropped 2026-10-25).
- Intent: three fixes from the 2026-07-18/19 hourly Telegram spam. EmptyFinalRetryMiddleware (#37) no longer retries a blank final on an unattended turn: the blank, or the `.` no-op sentinel, is the desired silent outcome and the retry re-sampled the model into narrating. The #34 narrated-silence backstop cap goes 120 to 280 chars, `calendar/schedule is clear` and `nothing ... attention` count as announcement phrasing, and a contrast/alert-marker veto (`but`, `however`, `urgent`, `moved`, `cancelled`) protects genuine content. httpx/httpcore are pinned to WARNING in the gateway bootstrap so the Telegram bot token no longer lands in the journal on every send.
- Files (since 2026-10-25): `backend/app/channels/manager.py` (narration backstop), `backend/packages/harness/deerflow/agents/middlewares/empty_final_retry_middleware.py` (`is_unattended_run`), `backend/packages/harness/deerflow/agents/middlewares/llm_error_handling_middleware.py` and `terminal_response_middleware.py` (EDITED upstream files, unattended blank final). The `app/gateway/app.py` pin is gone.
- Tests: `backend/tests/test_unattended_empty_response.py`, `backend/tests/test_empty_final_retry.py`, `backend/tests/test_unattended_silence.py`.
- Delete-when: upstream's empty-response recovery (`LLMErrorHandlingMiddleware` plus `TerminalResponseMiddleware`) honours a scheduled or unattended run notion that ends a blank final silently, and upstream grows an unattended turn notion that suppresses narration (the `manager.py` backstop).
- Upstream status: none sent.
- Sync 2026-09-23: kept. Upstream now also redacts httpx request URLs to scheme + host (`UrlRedactionFilter`); the WARNING pin stays as defense in depth and log-volume control. Two upstream WeCom/WeChat redaction tests raise the `httpx` logger to INFO locally, since the pin made them order-dependent.
- Sync 2026-10-25: RE-EXPRESSED at the model boundary; this fixes a live regression. Since the 2026-09-23 sync upstream #5080 (e89b12815) retried an unattended blank final once in `LLMErrorHandlingMiddleware`, then returned "...returned an empty response after one automatic retry..." flagged `deerflow_error_fallback`, so the run ended `error` and #128 reported it to Chronos as failed (verified: atlas-nicholas 6f150e7d, 2026-10-21); `TerminalResponseMiddleware` (a post-tool blank final becomes a visible error fallback) would have done the same once that retry was exempted. Now `is_unattended_run(runtime)` (public, in `empty_final_retry_middleware.py`) reads `runtime.context["unattended"]` (set by `manager._resolve_run_params` and the playbook web-chat route, the same signal as `write_policy.py`); `llm_error_handling_middleware._raise_for_empty_response(response, *, unattended)` returns instead of raising for a blank stop on an unattended run (no retry, no fallback, the run succeeds, the manager's silence branch suppresses the send and #45 reports `silent`), and `TerminalResponseMiddleware._apply` returns None on unattended runs. A response with no AIMessage at all still raises and retries (malformed, not a blank final). Interactive runs and subagents (their context carries no `unattended`) keep upstream's behaviour. The httpx/httpcore WARNING pin in `app/gateway/app.py` is DROPPED: upstream's `UrlRedactionFilter` is installed on the `httpx` logger and every root handler by `configure_logging` at lifespan start (before channels), upstream's `test_logging_config.py` pins the `api.telegram.org/bot<token>` case, and a live probe through a real `httpx.Client` logged `POST https://api.telegram.org/<redacted>`; the two #44 test tweaks in `test_channel_file_attachments.py` are reverted to upstream. Operators will see httpx INFO request lines (scheme and host only) in the journal again. Tests: `test_unattended_empty_response.py` (new: unattended blank stop kept without retry, sync and async; interactive keeps retry and fallback; malformed response still retried; post-tool fallback skipped only when unattended; a real `create_agent` graph ends the 6f150e7d shape silently after 2 model calls, and an interactive run with the visible error after 3).
- Sync 2026-12-20: upstream #9252 wraps model calls in fallback circuits; both empty-response sites now call `_raise_for_empty_response(response, unattended=is_unattended_run(...))` and then `_record_success(circuit_key, admission=admission)`. The Slack tier tests' model-config fakes gain `fallbacks=()`.

## Patch #45

**Patch #45 - Delivery-report callback for scheduled playbook fires** (record back-filled 2026-09-02; landed 2026-07-20 as 27a20421, fork PR #9)

- Class: argus-additive (`_delivery_report.py`) + argus-edit (manager outcome seams).
- Intent: Chronos expects a delivered|silent|failed callback per run; the gateway never called back, so every channel_notify run sat `running` for 1800s and closed as unreported. `report_delivery()` POSTs `{status, channel, chat_id, message_text, delivered_at, error}` to the run's `report_url` with the internal token, one retry, never raises (a report failure degrades to pre-#45 behavior). `PlaybookFireRequest` and `InboundMessage` carry an optional `report_url`; `manager._report_unattended_outcome()` fires at the silent (both unattended-suppression branches), delivered and failed seams.
- Files: `backend/app/channels/_delivery_report.py` (new), `backend/app/channels/manager.py`, `backend/app/channels/message_bus.py`, `backend/app/gateway/routers/playbooks.py`.
- Tests: `backend/tests/test_delivery_report.py`, `backend/tests/test_playbook_fire.py` (report_url flow-through, default None).
- Delete-when: upstream's scheduler (now a full service with its own notification delivery, no longer the 4fc08b4f MVP) offers an external completion callback a caller such as Chronos can register; reconcile together with #30/#43.
- Upstream status: none sent.
- 2026-09-25: the streaming `delivered` report had been nested under `if stream_error is not None:` (the upstream #4287 dedupe-release block), so clean streaming fires never reported. It now sits beside that block; `test_unattended_stream_reports_outcome_once` covers both outcomes.
- Sync 2026-10-25: the report block is split from upstream #7104's dedupe-release condition (`stream_error and not _keep_dedupe_key_after`); left nested, a run that continues after a dropped request (#128) would have been reported "delivered" with the error text. Order: publish, release (upstream's rule), then report: a continuing run sends none, a stream error reports failed, else delivered unless suppressed.
- Patch #172 (2026-11-07): the non-streaming final send reports `failed` (`"<channel> post failed: <code>"`, with the text) instead of `delivered` when the channel recorded a send error on the outbound (`_delivery_outcome.DELIVERY_ERROR_KEY`). `Channel._on_outbound` swallows send errors, so this is the only way the manager learns of one. Only Slack sets the key.

## Patch #46

**Patch #46 - `tool_search.exclude`: deferral opt-out for hot MCP tools** (record back-filled 2026-08-21; landed 2026-07-23 as 9803a9e3 — the #44-#52/#54 records were never written, this one is restored because #60 documents itself against it)

- Class: config-expressed (default `exclude: []` = upstream behavior).
- Intent: MCP tools defer to name-only by default; for hot most-turns tools
  the `tool_search` promotion round-trip costs more latency than their
  schemas cost context (measured ~13s/conversation on local-qwen,
  2026-07-23). `exclude` (read: exclude FROM deferral; preferred alias since
  #60: `always_bind`) pins matching final tool names always-bound.
- Files: `backend/packages/harness/deerflow/config/tool_search_config.py`,
  `backend/packages/harness/deerflow/tools/builtins/tool_search.py`, the
  assemble call sites.
- Tests: `backend/tests/test_deferred_setup.py` (TestExclude).
- Delete-when: with #60's `always_bind` alias, when upstream ships an
  equivalent pin list.
- Upstream status: none sent; generic candidate together with #60.

## Patch #47

**Patch #47 - Per-lead-model summarization overrides** (record back-filled 2026-09-02; landed 2026-07-30 as 8e2b51b5 + ca0cfe85, fork PR #11)

- Class: config-expressed (absent `per_model` = byte-identical behavior).
- Intent: `summarization` was one global block, but both the trigger and the summarizer depend on the lead model's window (local-qwen 131k vs glm-nw 1M: a glm run summarized at 8.7% of its window and handed a 1M-token thread to a 131k summarizer). `SummarizationConfig` gains `per_model` + `resolved_for(lead_model_name)`; only fields set on an override apply; the resolved view drops `per_model` so a second resolution cannot compound. `fraction: 0.7` is not an option because our LiteLLM aliases carry no model profile.
- Files: `backend/packages/harness/deerflow/config/summarization_config.py`, `backend/packages/harness/deerflow/agents/lead_agent/agent.py` (`_create_summarization_middleware(lead_model_name)`).
- Tests: `backend/tests/test_summarization_per_model.py`; ca0cfe85 relaxed two brittle stubs in `backend/tests/test_lead_agent_model_resolution.py`.
- Delete-when: upstream resolves summarization thresholds from the lead model without requiring a model profile.
- Upstream status: none sent; generic candidate.
- Sync 2026-09-11: kept. The explicit-null trim (6734fe90) is now identical to upstream (`trim_tokens_to_summarize` passed unconditionally), carry 0 for that line; the config doc line combines upstream's description with our "omit = 4000 / explicit null = skip" sentence.
- Sync 2026-10-25: RETIRED (decision d8). Upstream config expresses it since #4901 (2026-09-03): `summarization.model_name: null` (each lead summarizes itself), a `fraction` trigger anchored on the run model, and `context_window` on each `models[]` entry (the factory attaches a profile from it, so our LiteLLM aliases get a usable fraction). Removed: `SummarizationOverride`, the `per_model` field, `resolved_for()` and its call in `create_summarization_middleware`, the `lead_model_name` parameter and its call-site comment in `lead_agent/agent.py` (`_create_summarization_middleware` and its call are byte-identical to upstream), and `test_summarization_per_model.py`. Kept as accepted and ignored: `_ignore_retired_per_model` (a `model_validator(mode="before")` on `SummarizationConfig`) drops a `per_model` key and logs one WARNING per process, so a config that still has it loads and behaves as "no overrides" (verified against the real atlas-template block). Delete-when for the shim: no fleet config (22 atlas stacks, pythia, pyrrhus) carries `per_model`; then drop `_ignore_retired_per_model`, `_per_model_ignored_logged` and the three `TestRetiredPerModelIsIgnored` tests. Tests: `backend/tests/test_summarization_context_window_config.py` (new, 12 tests, real `create_chat_model` and `create_summarization_middleware`: local-qwen with `context_window: 137143` fires at 96,000 and not at 95,999; a 1,000,000-window model at 700,000; each lead is its own generation candidate; the summarizer is built with thinking off; a model without `context_window` loses the fraction clause and never fires; a list trigger is ORed; the retired block loads, logs once and is ignored). Template recipe (atlas-template, Argus side): `model_name: null`, `trigger: {type: fraction, value: 0.7}`, `keep: tokens 28000`, no absolute tokens backstop (trigger clauses are ORed, so a tokens clause would fire every model at that size, 1M windows included), and `context_window` on every model (local-qwen 137143, so 0.7 is the old 96,000; the twelve `per_model` leads keep their trigger and summarizer). Roll the template change out BEFORE promoting the image: stacks still on the old config would run every lead on local-qwen at 96k until it lands. Accepted changes: leads that had no `per_model` entry (qwen3.8-27b-cerebras, cerebras-oss, any claude-* or gpt-* lead) summarize themselves at 70% of their own window, and local-qwen's `context_window` drives the web context gauge and `inspect_run_status.context_fill` (137,143 instead of the served 262k). Summarizer thinking is now decided in `summarization_middleware._summary_model_thinking_enabled` (off unless the model's reasoning contract requires thinking), pinned by `TestSummarizerThinkingStaysOff::test_summary_model_is_built_with_thinking_disabled`.

## Patch #48

**Patch #48 - Fail-closed Pythia retrieval ring** (record back-filled 2026-09-02; landed 2026-07-30 as 8eec0f98)

- Class: argus-edit (of #11).
- Intent: retrieval was gated fail-open: an agent that declared no `pythia_ring` inherited `internal` from `PYTHIA_ROUTER_INJECT`, so UI threads on stacks whose agent opted out (`pythia_ring: none`) received six blocks of unrelated company knowledge per turn and the model learned to dismiss its own context (0.5 to 1.0s extra latency per turn). Retrieval now attaches only when an agent declares a known ring; absent, empty, `none` and unrecognised all mean no retrieval, in both the build gate and the constructor. `PYTHIA_ROUTER_INJECT` (alias `PYTHIA_RETRIEVAL_ENABLED`) is a kill switch only.
- Files: `backend/packages/harness/deerflow/agents/lead_agent/agent.py`, `backend/packages/harness/deerflow/agents/middlewares/pythia_retrieval_middleware.py`, `backend/packages/harness/deerflow/config/agents_config.py`.
- Tests: `backend/tests/test_pythia_retrieval_middleware.py`.
- Delete-when: together with #11 (Pythia retrieval is Argus-specific).
- Upstream status: n/a (Argus-specific).

## Patch #49

**Patch #49 - Omitted-item index in list-shaped tool-output previews** (record back-filled 2026-09-02; landed 2026-08-04 as 7dd2ed96; re-integrated into the synopsis preview by db9f5701 on 2026-08-20)

- Class: argus-edit.
- Intent: a head+tail preview of a `---`-separated list (kb-api's listing tools) kept the first and last item and silently dropped the middle while reading as complete; the 2026-08-03 daily review reported two 1:1s' minutes as not captured because they sat in the omitted span of a 22.6K `pythia_list_meetings` result. The preview marker now indexes the dropped blocks (first line each, cap 24 x 160 chars, `+N more`). Non-list previews are byte-identical; `_build_fallback` keeps its hard `max_chars` contract.
- Files: `backend/packages/harness/deerflow/agents/middlewares/tool_output_budget_middleware.py`.
- Tests: `backend/tests/test_tool_output_budget_middleware.py` (TestBuildPreviewOmittedBlockIndex).
- Delete-when: upstream's preview builder indexes omitted spans.
- Upstream status: none sent; generic candidate.
- Sync 2026-09-11: kept, wrapped in upstream's new `(preview, "externalized")` tuple return.
- Sync 2026-10-10: upstream's new early `return _keep_exit_marker_last(...)` had left the omitted-item index as dead code after a clean textual merge; the index is appended first and the exit marker kept last. `_budget_content` returns upstream's three-field `_BudgetedContent`.

## Patch #50

**Patch #50 - Connector call proxy and app overlay-tools proxy** (record back-filled 2026-09-02; landed 2026-08-11 as 8364d025, committing image drift that had shipped since 2026-08-06)

- Class: argus-additive (two routers) + argus-edit (auth and CSRF middleware exemptions).
- Intent: `/api/connectors/*` (legacy `/api/transformers/*` alias) proxy for app frontends with CORS for `apps-*` origins and credentials off; `/api/apps/{slug}/tools/{name}` overlay-tool proxy with two-layer scoping (infra `http-exposed-tools.json` plus per-app `app.json` `http_tools`); the auth middleware passes OPTIONS preflights and CSRF exempts both prefixes. Code comments in `tools_proxy.py` call themselves #51 because the merged PR #15 had already taken that number; the tools proxy is #50b in this ledger.
- Files: `backend/app/gateway/app.py`, `backend/app/gateway/auth_middleware.py`, `backend/app/gateway/csrf_middleware.py`, `backend/app/gateway/routers/tools_proxy.py` (new), `backend/app/gateway/routers/transformers_proxy.py` (new).
- Tests: none in the commit (landed verbatim from the running image); exercised by the Argus-side edge and transformer suites.
- Delete-when: together with the Argus app tier.
- Upstream status: n/a (Argus-specific).

## Patch #51

**Patch #51 - Inline connector prompts on the playbook fire endpoint** (record back-filled 2026-09-02; landed 2026-08-10 as 4bae86f6 (plus ruff commits 0d3d4d3a, b3b3130f), fork PR #15)

- Class: argus-edit (of #30).
- Intent: connector-pinned prompts live in Chronos's registry, not in `config/atlas-playbooks/`, so `PlaybookFireRequest` gains optional `prompt_text`; when set the file lookup is skipped and the path id is attribution only. 422 on whitespace-only or >64KB; date placeholders expand on both paths. Same internal-token trust boundary: the sender (Chronos) pins the prompt and gates the data frame.
- Files: `backend/app/gateway/routers/playbooks.py`.
- Tests: `backend/tests/test_playbook_fire.py` (TestFirePromptText).
- Delete-when: together with #30.
- Upstream status: n/a (Argus-specific).

## Patch #52

**Patch #52 - Scheduled fires deliver to root chats only** (record back-filled 2026-09-02; landed 2026-08-10 as c10080d6, fork PR #16)

- Class: argus-edit (of #30).
- Intent: `fire_playbook` iterated every store entry including per-topic thread rows, so one `hook:<connector>` thread (#51) made every scheduled fire deliver twice into the same chat: a coalesced doubled prompt, silence suppression lost, hourly `(No response from agent)` to the citizen. Filter to root rows (no `topic_id`); an only-topic store is 409 like no mapping.
- Files: `backend/app/gateway/routers/playbooks.py`.
- Tests: `backend/tests/test_playbook_fire.py` (TestFireTargetsRootChatsOnly).
- Delete-when: together with #30.
- Upstream status: n/a (Argus-specific).
- Note: the coalesce path appears to drop the unattended flag (an empty-final retry ran on an unattended merged turn despite #44); unreachable for scheduled fires after this patch, not fixed.
- Sync 2026-10-25: the note above is fixed: a coalesced burst now keeps the head message's fields, `unattended` included (see the coalesce section).
- Patch #172 (2026-11-07): the filter moved, unchanged, into `_root_chats()`; Slack on the relay transport takes the owner's DM from the router instead.

## Patch #53

**Patch #53 - Agent-level tool policy (`tool_policy.source: agent`)** (record back-filled 2026-09-02; landed 2026-08-11 as 457a984e, fork PR #18; runtime honouring followed in #58)

- Class: config-expressed (an agent without `allowed_tools` = upstream behavior; until 2026-10-25 the default `source: skills` was).
- Intent (as landed; see the Sync 2026-10-25 bullet for the current shape): config-gated alternative to upstream PR #2626's skill-union enforcement. Under `source: agent`, `AgentConfig.allowed_tools` is the run's whitelist (omitted = no restriction, `[]` = no tools, list = exactly those); the firing schedule's allowed-tools (#43) still union in and become the sole whitelist on an unrestricted agent, so unattended runs stay scopable; skill allowed-tools demote to documentation and tool_search promotion hints; subagents inherit the parent ceiling via run metadata (`agent_allowed_tools`).
- Files (since 2026-10-25): `backend/packages/harness/deerflow/agents/lead_agent/agent.py`, `backend/packages/harness/deerflow/config/agents_config.py`, `backend/packages/harness/deerflow/config/app_config.py` (field only), `backend/packages/harness/deerflow/config/tool_policy_config.py`, `backend/packages/harness/deerflow/tools/agent_tool_policy.py` (NEW, fork-owned), `config.example.yaml` (tool_policy block).
- Tests: `backend/tests/test_tool_policy_agent_source.py`.
- Delete-when: upstream ships an agent-level `allowed_tools` ceiling. (The PR #2626 line this used to watch went with upstream #6935, which deleted `skills/tool_policy.py`.)
- Upstream status: none sent; generic candidate.
- Sync 2026-09-11: kept; `parent_agent_allowed_tools` sits next to upstream's new `execution_capacity`/`acceptance_criteria`/recorder kwargs, `tool_policy` next to upstream's new `verification` field; upstream's `DeferredToolPromotionAuditMiddleware` is registered before `SkillToolPolicyMiddleware` as upstream requires.
- Sync 2026-10-10: found while merging: the subagent half has been dead since upstream #4497 (2026-07-28) removed the only call to `_apply_skill_allowed_tools`, so under `tool_policy.source: agent` subagents do not receive the parent's tool ceiling. Kept as is (its tests call the method directly); re-wire or drop is an open decision.
- Sync 2026-10-25: RE-EXPRESSED onto upstream #6935 (0d73798be), which deleted `skills/tool_policy.py` and `SkillToolPolicyMiddleware` (skill `allowed-tools` is metadata only; deletions accepted). The ceiling lives in the fork-owned `tools/agent_tool_policy.py` (`filter_tools_by_agent_allowed_tools` only), imported lazily in `_assemble_lead_agent` (a top-level import would pull `deerflow.tools.__init__` into `agent.py`'s import path). `tool_policy.source` is collapsed: `tool_policy_config.py` has `source: str | None = None`, any value loads, and a value other than `agent` logs one WARNING per value per process ("tool_policy.source='skills' is ignored ..."). The agent's `allowed_tools` (plus the schedule list, #43) applies whenever declared, on the default and the bootstrap assembly path, with no `source` check left; the lead reads `getattr(agent_config, "allowed_tools", None)`, so agent configs without the field still load. THINNED: the subagent half is removed (dead since upstream #4497, see the 2026-10-10 note; the open decision is closed): `SubagentExecutor._apply_skill_allowed_tools`, the `parent_agent_allowed_tools` init parameter and attribute, the `task_tool.py` kwarg and the `agent_allowed_tools` run-metadata key; the subagent ceiling is as wide as before (no agent or schedule ceiling). Not carried: `ALWAYS_AVAILABLE_BUILTIN_TOOL_NAMES` (`ask_clarification`, `view_image`, `read_file`, `tool_search`, `describe_skill`, `review_skill_package`): it only exempted tools from the skill policy, the agent ceiling never applied it (that gap is why #144 existed; #144 was dropped 2026-10-25, decision d6), and carrying it would widen every schedule allowlist; #162's `ask_clarification` line retires with it. Tests: `test_tool_policy_agent_source.py` rewritten (tri-state, schedule union, skill declarations are documentation, any `source` loads, an ignored value is logged once, lead assembly applies the ceiling with `source` None, agent or skills, the schedule list scopes an unrestricted agent whatever the source); `TestAgentSourceToolPolicy` removed from `test_subagent_executor.py` (upstream's `test_skill_tool_authority.py` covers "skill allowed-tools never narrow lead or subagent"). The documented rollback ("set `tool_policy.source: skills`") no longer exists. Stale text left for its owners: the `app_config.py` field description ("which allowed-tools declarations gate..."), the #43 comments in `manager.py` and `message_bus.py`, and the atlas-template comment "Rollback: set source: skills" (Argus side).
- Sync 2026-11-28: the ceiling filter runs on the output of upstream's `restrict_batch_continuation` at both call sites (bootstrap and regular agent), so both narrowings apply.

## Patch #67

**Patch #67 - Rejoin an in-flight run on WebUI reload + disconnect-safe viewer joins**

- Class: generic-upstreamable (frontend-new-file + edits to upstream
  `hooks.ts`/`message-list.tsx`/`subtask-result.ts`/`api-client.ts` +
  `0`-default backend param on existing join endpoints).
- Intent: #59 made WebUI runs survive navigation (`onDisconnect: continue`),
  but the only reload-rejoin path was the SDK's `reconnectOnMount`, which reads
  a `sessionStorage` key written only by the submitting tab. A new tab, closed
  browser, or shared link has no key, so reopening a thread whose run is still
  active server-side renders stale history: `isLoading` stays false, the last
  turn looks settled ("Completed in …"), and dangling `task` tool calls surface
  as "Subtask failed" — even though the subagents are still running.
  This adds `useActiveRunRejoin`: on mount, when no stream is live and the SDK
  same-tab key is absent, it lists the thread's runs, rejoins the newest
  active one via the SDK `joinStream` (writing the reconnect key so Stop/cancel
  keep working), and exposes its id. Existing machinery owns every race:
  terminal-before-join (api-client preflight skips), evicted buffer
  (`stream_replay_gap` recovery), other-worker 409 (inactive).
  Backend safety: channel/scheduled runs are created with `on_disconnect=cancel`
  (SDK default when `stream_resumable` is unset), so a viewer that joined such a
  run and navigated away would have cancelled it. The join/stream endpoints now
  honor a tristate `cancel_on_disconnect` query param (None = run's own policy,
  false = never, true = cancel); the SDK always sends `cancel_on_disconnect=0`
  on `joinStream`, so viewer rejoins never abort work they did not start.
  Frontend fallback: `derivePendingSubtaskStatus` gains `owningRunIsActive`;
  a dangling call whose owning run is the rejoined active run renders
  `in_progress` instead of `failed`, covering the pre-`isLoading`-flip window
  and join-failure degradation.
- Files: `frontend/src/core/threads/active-run-rejoin.ts` (NEW),
  `frontend/src/core/threads/hooks.ts` (+hook call, +`activeRunId` return),
  `frontend/src/core/api/api-client.ts` (export `rememberReconnectRun`),
  `frontend/src/components/workspace/messages/message-list.tsx` (+prop,
  pass `owningRunIsActive`), `frontend/src/components/workspace/{chats/chat-page,
  sidecar/sidecar-panel}.tsx` +
  `frontend/src/app/workspace/agents/[agent_name]/chats/[thread_id]/page.tsx`
  (thread `activeRunId`), `frontend/src/core/tasks/subtask-result.ts`
  (+param), `backend/app/gateway/services.py` (`_should_cancel_on_disconnect`
  + `sse_consumer` override), `backend/app/gateway/routers/thread_runs.py`
  (`join_run`/`stream_existing_run` +tristate param).
- Tests: `backend/tests/test_gateway_services.py` (resolver + 4-case
  parametrized override), `frontend/tests/unit/core/threads/active-run-rejoin.test.ts`
  (`pickActiveRun`), `...active-run-rejoin.dom.test.tsx` (5 rejoin-hook cases),
  `frontend/tests/unit/core/tasks/subtask-result.test.ts` (+4 fallback cases).
- Delete-when: upstream `@langchain/langgraph-sdk` `useStream` reconnects to an
  active run discovered at runtime (not just a same-tab sessionStorage key),
  and the join endpoints honor `cancel_on_disconnect` upstream.
- Upstream status: none sent. Supersedes the unmerged #42 `isLastGroup`
  approach by fixing the root cause (rejoin) plus a scoped fallback; #42's
  commit is not in argus history.
- Sync 2026-09-11: the BACKEND half is DROPPED as subsumed. Upstream bf740ffa (#5041) makes every join surface (`join_run`, `_stream_existing_run`) call `sse_consumer(..., apply_on_disconnect=False)`, so an observer disconnect can never cancel a run; that is strictly stronger than our tristate `cancel_on_disconnect` override. Removed: the query param, `_should_cancel_on_disconnect`, and its two tests in `test_gateway_services.py`. The frontend half (rejoin on reload, `owningRunIsActive` fallback) is kept unchanged.
- Sync 2026-09-23: the REJOIN is DROPPED as subsumed. Upstream #5536 adds the
  same recovery inside `useThreadStream` (lists the thread's runs, joins the
  newest active one, writes the reconnect pointer, bounded retries, remembers
  SDK-completed run ids). Keeping both would have joined every reopened run
  twice. Removed: `core/threads/active-run-rejoin.ts`, its hook call and both
  test files (the `.dom` test path now holds upstream's). Kept: the
  `owningRunIsActive` fallback in `derivePendingSubtaskStatus`, now fed by
  upstream's `activeRunId`, and the `activeRunId` prop threading to
  `MessageList`/sidecar.
- Sync 2026-10-10: the `owningRunIsActive` fallback now lives in upstream's `core/tasks/subtask-render.ts` (`collectRenderedSubtasks(..., activeRunId)`), which moved subtask collection out of `message-list.tsx`.
- Sync 2026-10-25: kept. `activeRunId` is threaded again through both chat pages (rebuilt on upstream #7249), `sidecar-panel.tsx` and `message-list.tsx` (into `collectRenderedSubtasks`); `owningRunIsActive` in `core/tasks/subtask-result.ts` is untouched.
- Sync 2026-12-20: upstream #9494 passes `activeRunId` to `collectRenderedSubtasks` as an option, so the fork's fifth positional argument goes; the owning-run fallback reads the option. `MessageList` keeps `null` for no active run and passes `activeRunId ?? undefined`.
- Sync 2026-12-29: `subtask-render.ts` follows upstream's evidence-based loading rule; the fallback compares the tagged run (`taskRunId(message)`), so an untagged step is never taken for the active run's.

## Patch #68

**Patch #68 - Loop-detection: result-aware hard-stop gating + `no_hard_stop_tools`**

- Class: argus-edit (behavioral edits to upstream middleware + config; the
  `no_hard_stop_tools`/`recoverable_retry_limit` halves are config-expressed,
  and the whole patch is a generic-upstreamable candidate).
- Intent: Layer 1 hard-stops on identical `(tool, args)` hashes without
  looking at WHY the model is retrying. When the tool's own stamped
  `deerflow_tool_meta` says the failure is model-recoverable (`no_results`,
  `not_found`, `permission`), ToolProgressMiddleware deliberately keeps the
  tool WARNED-not-BLOCKED ("the model can fix this by changing strategy") —
  but loop detection killed the run on the identical retry anyway. Observed:
  atlas-nicholas 2026-08 (thread b8a3dcd1), 8 identical `code_search_logs`
  calls each answered "No log entries for '...'" ended the whole run with an
  empty forced final answer, destroying accumulated investigation work. As
  the stacks operate more and more as coding harnesses, this class of
  false-positive kill became the top source of frustration.
  Changes:
  1. **Result-aware gate**: a Layer-1 hard stop downgrades to an escalating
     warning when EVERY repeated tool's most recent result meta is a
     model-recoverable soft failure. The stop still fires unchanged for
     `success` results (classic identical re-read runaway), unrecoverable
     errors (auth/config/internal/rate_limited), metas stamped
     `source=progress_middleware` (tool BLOCKED — hammering it is a real
     loop), and missing meta (conservative).
  2. **`recoverable_retry_limit`** (default 24, ~3x a typical hard_limit):
     downgrades are bounded — past this many identical calls the detector
     stops coddling and hard-stops anyway, bounding the quadratic context
     cost of a loop that ignores escalating warnings.
  3. **`no_hard_stop_tools`** (default `[]`): absolute per-tool opt-out from
     hard stops on both layers (warn-only forever); cost backstops are
     token_budget + run_deadline. Applies only when the whole repeated call
     set is exempt.
  4. **Layer 2 stays meta-blind** (volume cap, not identical-repeat
     detection) — only `no_hard_stop_tools` exempts there;
     `tool_freq_overrides` already exist for legitimately chatty tools.
  5. **Actionable warnings**: warn/downgrade messages now name the tools and
     the repeat count, and the downgrade message carries the meta's
     `recommended_next_action` as concrete advice ("rewrite the query:
     change the search terms, filters, or scope") instead of a bare
     "wrap up".
  6. **Empty-result markers** in `tool_result_meta.py`: `_PARTIAL_MARKERS`
     and the `no_results` error rule grow the real fleet phrasings
     ("no log entries", "no code matches", "no matches found", "no matching",
     "no entries", "no events", "no rows", "nothing found", bare "no
     results") so those bodies stamp `partial_success/rewrite_query` —
     without this, "No log entries for ..." classified as plain `success`
     and neither tool_progress stagnation nor the new gate could see it.
- Files: `backend/packages/harness/deerflow/agents/middlewares/loop_detection_middleware.py` (EDITED),
  `backend/packages/harness/deerflow/config/loop_detection_config.py` (EDITED),
  `backend/packages/harness/deerflow/agents/middlewares/tool_result_meta.py` (EDITED),
  `config.example.yaml` (EDITED, loop_detection section docs)
- Tests: `backend/tests/test_loop_detection_middleware.py` (EDITED,
  +`TestResultAwareHardStopGating` with 15 cases),
  `backend/tests/test_loop_detection_config.py` (EDITED, +5),
  `backend/tests/test_tool_result_meta.py` (EDITED, +14 parametrized)
- Delete-when: upstream ships an equivalent result-aware hard-stop gate
  (consulting `deerflow_tool_meta` recoverability before stripping
  tool_calls), or upstream adopts `no_hard_stop_tools`. The marker list is
  independently upstreamable and may land separately.
- Upstream status: none sent (strong PR candidate; the gate rationale cites
  Gemini CLI's loop-recovery design, which soft-recovers before killing).
- Sync 2026-09-11: re-expressed onto upstream's `_LoopDecision` shape after e7c059d8 (#5245 hard-stop ordering), 9b32b5d8 (#5127 event persistence), 13f0a7f2 (#4863 extension observers) and 36ce7590 (#5344 per-run state). The Layer-1 downgrade is a `warn` decision with a new `downgrade: "recoverable_retry" | "exempt_tool" | None` field. Four behaviour decisions: (1) a downgraded hard stop no longer short-circuits Layer 2 (upstream requires warnings not to skip frequency accounting), so a Layer-2 hard stop can supersede it; it still escalates per call because it is never marked "already warned" (default `recoverable_retry_limit` 24 < freq hard 50, so defaults are unchanged); (2) downgrades are persisted to the run journal as `action="warn"` with `changes["downgrade"]`, added only when set so upstream's exact-equality event tests stay untouched; (3) `release_policy_parameters()` now includes `read_file_bucket_size_lines`, `no_hard_stop_tools`, `recoverable_retry_limit`; (4) upstream's `_WARNING_MSG` stays defined but Layer-1 warnings use our actionable text. Tests ported from `_get_thread_id` to `_run_scope_key` indexing.
- Sync 2026-10-25: re-expressed onto upstream #6804 (80a71b090, save-first loop warnings). `_TOOL_LOOP_WARNING_MSG`, `_RECOVERABLE_RETRY_MSG` and `_TOOL_EXEMPT_RETRY_MSG` keep the named tools, count, outcome and action text and now end "... or stop repeating them/the call/it and wrap up now. " plus upstream's `_WRAP_UP_INSTRUCTIONS` (save first, one bounded read-before-write retry, then the final answer). Layer 2's `_TOOL_FREQ_EXEMPT_MSG` and #100's `_TOOL_FREQ_FRESH_MSG` are unchanged; #69, #82, #83 and #100 kept as merged.
- Sync 2026-11-21: THINNED to the identical-call gate. Upstream #8248 made the per-tool frequency layer a metric, so the volume-cap half is gone and `no_hard_stop_tools` applies to identical calls only. Upstream #7986 removed classification by words, so the gate keeps its own empty-result marker list (success bodies up to 600 characters) and treats an error as recoverable unless its type is auth, rate_limited, transient, config or internal.
- Sync 2026-11-28: `capacity` (upstream #8608, a full sandbox pool, stamped `recoverable_by_model=True` with `retry_later`) joins `_UNRECOVERABLE_ERROR_TYPES`, so repeated capacity failures hard-stop like `transient` instead of drawing up to `recoverable_retry_limit` warnings; test `test_sandbox_capacity_error_keeps_hard_stop`. Upstream #8531 now compares a repeated call's output rather than the stored bytes, so the identical-call gate sees MCP and externalized results as repeats for the first time.
- Sync 2026-12-29: upstream adds a stagnation layer (ping-pong and near-identical calls) with hard stops of its own. `no_hard_stop_tools` covers it: such a stop becomes the escalating `_TOOL_EXEMPT_STAGNATION_MSG`. The layer is off by default in the fork (`stagnation_detection_enabled: false`) until a canary has shown what it stops. Upstream's `test_loop_detection_result_progress.py` runs with `recoverable_retry_limit=0`, which switches this patch's gate off.

## Patch #69

**Patch #69 - Loop-detection: near-duplicate SUCCESS downgrades (content Jaccard)**

- Class: argus-edit (behavioral extension of patch #68's gate; generic-
  upstreamable candidate alongside it).
- Intent: patch #68's gate honored the stamped `deerflow_tool_meta` only —
  `status == "success"` always kept the hard stop ("classic re-read").
  But a success whose CONTENT is a near-duplicate of the tool's own recent
  successes carries the same "no new information" signal as a `no_results`
  soft failure, and ToolProgressMiddleware already treats it that way
  (Jaccard over recent word sets). Observed: thread 9dc15e99 (2026-08-27,
  after #68's fleet rollout), a paired `pythia_query` call re-issued the
  IDENTICAL pair ≥5 times within the window, each round returning the same
  successful chunks (scores varying marginally), and the run died at
  hard_limit 8 with another empty `[FORCED STOP]` — the user's exact same
  complaint class #68 was meant to fix. The gate now compares the stamped
  content: near-duplicate → downgrade to the escalating warning (bounded by
  `recoverable_retry_limit` like all other downgrades); success with FRESH
  content keeps the hard stop (true re-read/progress detection). The
  similarity helpers (`word_set`, `is_near_duplicate`) are reused from
  ToolProgressMiddleware, threshold 0.8 / min_words 10 (ToolProgressConfig
  defaults), judged per tool name over latest result + up to 3 priors.
  Content too short to judge, like missing meta, remains the conservative
  hard stop. `_outcome_phrase` gains a "near-duplicate results" branch so
  the downgraded warning names what the model is doing.
- Files: `backend/packages/harness/deerflow/agents/middlewares/loop_detection_middleware.py` (EDITED)
- Tests: `backend/tests/test_loop_detection_middleware.py` (EDITED, +5 cases
  in `TestResultAwareHardStopGating`: paired-near-duplicate downgrade,
  retry-limit bound, distinct-content keeps stop, short-content conservative
  stop, whole-set similarity rule)
- Delete-when: upstream ships content-similarity-aware gating (or accepts
  this PR along with #68's gate).
- Upstream status: none sent.
- Sync 2026-09-11: kept on the re-expressed gate; `word_set`/`is_near_duplicate` are still exported by upstream's `tool_progress_middleware`.
- Sync 2026-09-23: kept. Upstream refactored audit recording onto `resolve_audit_recorder()`, which returns `agent_id`; the #68 downgrade `changes` dict now uses it (it referenced an undefined `context`).

## Patch #70

**Patch #70 - Surface missing durable run-event storage** (record back-filled 2026-09-02; landed 2026-08-27 as 477d652a, fork PR #44)

- Class: generic-upstreamable.
- Intent: the a97e7b74 postmortem found every Argus schema missing `run_events` while stacks configured `run_events.backend=db`: `database.backend` defaulted to memory, `make_run_event_store` fell back to `MemoryRunEventStore` silently, and persistence bootstrap never ran. Now the factory logs ERROR when `run_events.backend=db` has no SQL session factory, and bootstrap reflects `has_run_events` and logs ERROR when a versioned PostgreSQL schema lacks the table, without auto-creating it (schema repair must be deliberate).
- Files: `backend/packages/harness/deerflow/persistence/bootstrap.py`, `backend/packages/harness/deerflow/runtime/events/store/__init__.py`.
- Tests: `backend/tests/test_persistence_bootstrap.py`, `backend/tests/test_run_event_store.py`.
- Delete-when: upstream fails loudly on a db run-event backend without a session factory.
- Upstream status: none sent; generic candidate.

## Patch #72

**Patch #72 - Atomic edit batching + soft execution-phase budgets**

- Class: config-expressed (generic behavior with disabled defaults; Argus
  enables the soft budgets in Atlas project configuration).
- Intent: Local models lose most wall time to a model round trip between each
  tiny read and edit. `str_replace.replacements` applied up to 50 ordered edits
  to one in-memory file copy and persisted only when every entry succeeded
  (retired 2026-12-20 onto upstream #9190's `edits`).
  ToolProgressMiddleware can also issue soft hints after a configurable streak
  of successful read/search calls and at configurable total-call intervals so
  the model freezes findings and advances to implementation/verification.
  These counters never block tools or terminate a run.
- Files: `backend/packages/harness/deerflow/sandbox/tools.py` (EDITED),
  `backend/packages/harness/deerflow/agents/middlewares/tool_progress_middleware.py`
  (EDITED), `backend/packages/harness/deerflow/config/tool_progress_config.py`
  (EDITED), `config.example.yaml` (EDITED).
- Tests: `backend/tests/test_str_replace_batch.py` (DELETED 2026-12-20),
  `backend/tests/test_tool_progress_middleware.py` (EDITED),
  `backend/tests/test_config_duplicate_keys.py` (ADDED).
- Delete-when: upstream provides atomic same-file edit batches and general
  soft exploration/execution phase budgets with equivalent semantics.
- Upstream status: none sent.
- Sync 2026-09-11: `str_replace` re-expressed on upstream's signature (`path, old_str=None, new_str=None, description="", replace_all=False, replacements=None`; the async wrapper forwards all six). `backend/tests/test_tool_args_schema_no_pydantic_warning.py` (new upstream file) has two `str_replace` rows updated, marked `[argus patch #72]`. The four-line `CHANGELOG.md` entry this patch added is dropped: that file is upstream's release log.
- Sync 2026-09-11, guidance budget: `backend/packages/harness/deerflow/sandbox/AGENTS.md` is 40,908 bytes upstream against a 40,960 soft budget enforced by `test_agent_guidance_check.py`, so this patch's paragraph there is now one clause, and the #81/#82 command-classification paragraph moved to `agents/middlewares/AGENTS.md`, which has room. Same cause in `backend/AGENTS.md` (#73's section condensed to one line) and `backend/app/gateway/AGENTS.md` (the #67 backend-half paragraph deleted with the patch half it described). Any fork sentence added to a near-budget upstream guidance file fails that gate.
- Sync 2026-11-28: the batch loop calls upstream #8662's `_replace_keeping_line_endings` per entry; the `_match_line_endings` helper it used is gone upstream (left as merged, every batch edit raised NameError). A CRLF file keeps its endings; not-found and the batch error texts are unchanged. Return type follows upstream to `str | ToolMessage` (#8608 capacity results).
- Sync 2026-12-12: batch mode skips upstream #8834's top-level `new_str` placeholder guard (`new_str` is None in a batch, so every batch edit raised AttributeError as merged) and runs it per entry instead; upstream's read-only roots (#8589) and refusal to write back a failed read (#9074) apply before the batch. Tests in `test_str_replace_batch.py`.
- Sync 2026-12-20: the batch half RETIRED. Upstream #9190 ships `str_replace(edits=[{old_str, new_str}, ...])`: every anchor is found once in the original file, edits may not overlap, and one validated write follows; the placeholder guard runs per edit (checked against #72's test cases). What upstream does not have, ordered edits that build on each other and a per-entry `replace_all`, is #73's `workspace_patch`, which Atlas binds and the lead prompt already prefers for batches. `str_replace` is upstream's tool (`_StrReplaceArgs`, extra arguments forbidden, so a stale `replacements=` call gets a schema error); `_MAX_STR_REPLACE_BATCH_SIZE` became #73's `_MAX_WORKSPACE_PATCH_REPLACEMENTS`. `test_tool_args_schema_no_pydantic_warning.py` is upstream's again. The soft budgets and duplicate-key loading stay.

## Patch #73

**Patch #73 - Agent execution and context efficiency controls**

- Class: config-expressed (generic controls with conservative defaults; Atlas
  opts into the routing and run-budget behavior in project config).
- Intent: reduce model round trips and prompt overhead without weakening task
  completion. Adds deterministic high-confidence skill auto-routing (the
  adaptive no-thinking follow-ups were dropped 2026-10-25), bounded multi-file
  inspect/patch tools, model-call warning/hard caps, post-write hash
  propagation, normalized tool-failure metadata, and a smaller lead prompt.
- Files: lead-agent assembly/prompt,
  skill-routing middleware/config, run limits, read-before-write/result
  metadata, sandbox batch tools, `config.example.yaml` and their focused tests.
- Tests: fork PR #49 required checks, including backend, replay, and workspace
  batch-tool coverage.
- Delete-when: upstream provides equivalent independently configurable controls.
- Upstream status: none sent.
- Sync 2026-09-11: kept (`AdaptiveReasoningMiddleware`, `SkillAutoRoutingMiddleware`, `lead_model`/`routine_model`, `workspace_inspect_tool`/`workspace_patch_tool` still exported at module level for the 21 stack configs, input-sanitization tag names plus upstream's `background_task_event`, read-before-write mark refresh and non-blocking lock now inside upstream's `sandbox_authorization_scope` wrappers; upstream adopted the same read-before-write semantics in its own tests). DROPPED dead code that the 2026-08-15 rebase had re-added: `SubagentExecutor._load_skill_messages` (no caller at base, upstream or ours) and a duplicate `effective_user_id =` line in `client.py` (upstream hoisted it into the graph-cache-key block).
- Sync 2026-09-11, behaviour decision recorded: `tool_result_meta._sync_message_status` keeps LangChain's public `ToolMessage.status` equal to our richer meta. Upstream's new `test_command_tool_result_semantics.py` asserts the opposite for command receipts ("producer did not set status=error", so the public field stays `success` while meta and receipt say `error`); both of its assertions are adapted, because `ReadBeforeWriteMiddleware` reads `message.status` to decide whether a write landed and a bash write that exits non-zero must not refresh the read mark. Both signals now agree rather than disagreeing.
- Sync 2026-09-23, guidance budget: upstream's inherited chains now sit within 16 bytes of the 98,304 hard limit (`scripts/check_agent_guidance.py`), so `backend/AGENTS.md` carries NO fork text (the #73 one-liner is removed; this section is the reference) and `agents/middlewares/AGENTS.md` keeps a single pointer line to #72-#85.
- Sync 2026-09-23: the ReadBeforeWrite uncontended `acquire(blocking=False)` fast path now lives inside upstream's cancellation-safe `_acquire_gate_lock` (#5528 family). The cancellation tests' lock doubles model a held lock for the non-blocking try.
- Sync 2026-10-10: the uncontended-acquire shortcut in `read_before_write_middleware.py` is retired (upstream #6511's lock covers it); the write-mark call follows upstream's `_extract_tool_message(..., tool_call_id=)`. `_sync_message_status` now keeps the tool's own status under `additional_kwargs['argus_tool_status']` (`tool_reported_status()`), and the subagent executor's direct-return failure check (upstream #6083) reads that, so a direct result whose report text starts with "Error:" is not a failed subagent. #93's receipt stamp is a helper called from both the sync stamp and upstream's async twin.
- Sync 2026-10-25: `workspace_inspect_tool`/`workspace_patch_tool` keep their names and module path (`deerflow.sandbox.tools`), placed before upstream #7374's `_reject_elision_placeholder_content`; `workspace_patch` only does `old_str`/`new_str` replacements (like `str_replace`, which upstream did not guard), so it needs no elision guard. Upstream's `test_gateway_sandbox_shutdown.py` is adapted because this patch's post-write mark reads a newly written file a second time. The adaptive-reasoning part (off on every stack since 2026-09-09) is left in place for the decision d5 follow-up.
- Follow-up 2026-10-25 (decision d5): adaptive reasoning DROPPED. Removed `adaptive_reasoning_middleware.py`, `config/adaptive_reasoning_config.py` and `test_adaptive_reasoning_middleware.py`; `build_middlewares(adaptive_reasoning_model=)`, the routine-model build in `_assemble_lead_agent`, and in `client.py` the cache-key entry and the hoisted `lead_model`/`routine_model` (the embedded client's model line is upstream's again; `test_client.py` key tuple restored); the `AppConfig.adaptive_reasoning` field, the `config.example.yaml` block and the README clause. A stack config's top-level `adaptive_reasoning:` block still loads (AppConfig allows extra keys) and is ignored: Atlas stacks set `enabled: false`; pyrrhus and `projects/_template` set `enabled: true`, so pyrrhus loses its no-thinking follow-ups. Pinned by `test_retired_patch_config_keys.py`. The `exit_code` meta key this patch added went with #143 (decision d6).
- Sync 2026-11-28: `workspace_patch` matches through `_replace_keeping_line_endings` like `str_replace`. AIO reads now return CRLF intact (upstream #8662), so the literal `old in updated` check would have answered not-found on a CRLF file where it used to match and silently rewrite the file as LF.
- Sync 2026-12-12: `workspace_inspect` and `workspace_patch` refuse a failed AIO read (as merged they hashed the error text and patched it into the file, the bug upstream #9074 fixed in `str_replace`); `workspace_patch` refuses read-only roots (#8589) and placeholder text as new content (#8834), like the other write tools. Tests in `test_workspace_batch_tools.py`.
- Sync 2026-12-20: `workspace_patch` keeps its own cap, `_MAX_WORKSPACE_PATCH_REPLACEMENTS = 50` (the constant it shared with #72's retired batch), and sits after upstream #9190's `_StrReplaceTool` wrapper. The lead prompt keeps this patch's condensed File Management text against upstream's longer one; `test_lead_agent_prompt.py` checks the condensed upload line instead of upstream #9286's format list.
- Sync 2026-12-29: upstream #9404 checks and writes a single `str_replace` from one locked snapshot and returned before the post-write mark; both paths now stamp it (one read after the write). `loop_detection_middleware.py` ignores that mark for appends and for edits that put their match back, which would otherwise look new every time; an edit that consumes the next match still counts as progress. Test: `test_writes_without_a_reread`.

## Patch #74

**Patch #74 - Recursive completion-ledger compaction handoff**

- Class: argus-edit (generic correction to the default summarization behavior;
  an operator custom prompt still overrides it).
- Intent: long implementation runs repeatedly regressed from "ready to write"
  back to repository/database orientation after compaction. The default summary
  is now a recursively merged execution ledger with explicit completed work,
  artifacts/evidence, pending work, exact next action, and do-not-repeat items.
  Durable-context injection marks that ledger as a past-tense handoff rather
  than a new request and directs the agent to continue from the exact next
  action unless newer evidence invalidates completed work.
- Files: `summarization_middleware.py`, `durable_context_middleware.py`,
  `summarization_config.py`, middleware guide.
- Tests: summary prompt contract, prior-ledger merge input, custom prompt
  override, and durable-context continuation contract.
- Delete-when: upstream's default summary is a recursive execution ledger and
  its reinjection contract prevents completed-to-pending phase regression.
- Upstream status: pending replay evidence before proposing upstream.
- Sync 2026-09-11: kept; the ledger prompt now names the `<active_user_request>` block introduced by #75's re-expression.
- Sync 2026-10-25: re-expressed onto upstream #6918 (246456694), chunked full-coverage compaction (`_next_summary_step`, `_asummarize_prompt`, up to 64 chunks, `_bound_summary_carry` at half the step budget, PII redaction of the source before splitting). `_EXECUTION_LEDGER_SUMMARY_PROMPT` stays the default through `kwargs.setdefault("summary_prompt", ...)` (an operator `summary_prompt` still overrides) and now applies once per chunk. The MERGE RULES are reworded for the fold: history folds oldest to newest and the existing summary may be the previous step's ledger; a slice can start or end inside a message; a carry cut by `_bound_summary_carry` is marked `[summary shortened]`, and sections or items missing at the marker were dropped for space, never evidence of pending, failed or repeated work; a heading lost in the cut is rebuilt from new evidence or written "Not retained", never "None"; decisive facts go first in each section because an oversized ledger loses its middle. On the fleet `trim_tokens_to_summarize: null` means one unbounded step, so the carry is never shortened there. Files: `summarization_middleware.py`, `summarization_config.py` (`summary_prompt` description), `backend/docs/summarization.md` (default prompt behaviour now describes the ledger), `config.example.yaml` (`summary_prompt` comment). Tests: `test_summarization_summary_text.py::test_default_prompt_requires_recursive_execution_ledger` (updated; pins the exact `_SHORTENED_SUMMARY_MARKER` text), `::test_custom_summary_prompt_remains_an_operator_override`. Delete-when unchanged in substance: upstream's default summary is a recursive execution ledger whose merge contract survives carry shortening.
- Sync 2026-11-21: the default summary prompt stays the execution ledger, with upstream #8114's ACTIVE USER REQUIREMENTS section added; `from_config` and the default both use it, so upstream's built-in prompt does not replace it.
- Sync 2026-12-12: the three handoff lines follow upstream #7334's two supersession lines in `_AUTHORITY_CONTRACT`.
- Sync 2026-12-29: the ledger prompt's merge rules carry upstream's source labels (`[user message]`, `[tool result]`, `[assistant]`, `[source unclear]`), so a tool's recommendation is not remembered as the user's choice.

## Patch #75

**Patch #75 - Preserve active user request in compaction input**

- Class: argus-edit (generic correctness follow-up to patch #74).
- Intent: the latest real user request is deliberately rescued out of the
  compacted message window, but that also hid the full objective and acceptance
  criteria from the summary model. The execution ledger could enumerate
  completed work yet still guess that later phases were undefined. Copy the
  rescued request into the escaped summary input so `ACTIVE OBJECTIVE`,
  `PENDING`, and `EXACT NEXT ACTION` are grounded in the actual current task.
- Files: `summarization_middleware.py`, middleware guide.
- Tests: end-to-end automatic compaction prompt capture proves the rescued
  request is present and XML block delimiters in user content remain escaped.
- Delete-when: the upstream summarizer receives the preserved current request
  or an equivalent durable objective independently of the compaction slice.
- Upstream status: pending canary replay evidence.
- Sync 2026-09-11: re-expressed. Upstream f8f6cde2 (#5248) trims `<new_messages>` with a budget and pins that the rescued request is not history; our inline "ACTIVE USER REQUEST ... MESSAGES BEING COMPACTED" prefix ate that budget and leaked into `<new_messages>`. Now an own `<active_user_request>` block, escaped, bounded separately, emitted ahead of `<existing_summary>`/`<new_messages>`, only when there is history to compact. Upstream tests adjusted: two `CURRENT_REQUEST not in prompts[0]` assertions in `test_summarization_summary_text.py` narrowed to the `<new_messages>` section; `active_user_request` added to `_EXEMPT_BLOCK_TAGS` in `test_input_sanitization_middleware.py`.
- Sync 2026-09-23: `_active_user_request_text` uses `is_genuine_user_message` (upstream #5416), so a Human Input Card reply counts as the active request, matching upstream's preserved-request anchor.
- Sync 2026-10-25: re-expressed onto upstream #6918's chunked compaction. `_active_user_request_text(state["messages"])` is passed from `compact_state`/`acompact_state` into `_summarize_with`/`_asummarize_with` (new keyword `active_user_request`). New `_bound_active_user_request` PII-redacts the request (the same `redact_text` as source and carry) and bounds it once per pass to a quarter of the step budget (`_ACTIVE_USER_REQUEST_BUDGET_DIVISOR = 4`), keeping head and tail around `[request shortened]`; whole when the budget is null; omitted with a warning when not even the marker fits (compaction then runs exactly as upstream's). `_next_summary_step` subtracts the request's tokens from `available`, and `_build_summary_input_text` counts them and renders the escaped `<active_user_request>` ahead of `<existing_summary>`/`<new_messages>`, only when there is history. Split per step: carry at most 1/2, request at most 1/4, source the rest. `release_policy_parameters` gains `active_user_request_budget_fraction: 0.25`. Tests (`test_summarization_summary_text.py`): the request in every chunk prompt with the three raw sections within budget (sync and async), a 1,000-character request with a 400 budget bounded with both ends kept while compaction still covers all history, a null budget keeps it whole, an unfittable request is omitted, the escaped block order. Upstream's `test_summarization_cost_recovery.py::test_exactly_64_chunks_can_finish_with_an_extra_fallback_attempt` sizes its 64-chunk source as `budget - carry - len("Human: current")` per call (the request rides in every call); `test_extension_system_model_calls.py` is upstream's (it stubs `_asummarize_prompt`, our lambda edit is obsolete).
- Sync 2026-11-28: the prompt renders through upstream #7667's `_render_summary_prompt` (an unrenderable `summary_prompt` skips compaction instead of failing the turn) with the bounded active request still passed in; the policy fingerprint keeps `active_user_request_budget_fraction` next to upstream #8437's `reject_length_capped_summary` and detector names.
- Sync 2026-12-20: the active request skips framework todo reminders (`is_todo_reminder_message`, upstream #9314), including pre-#2907 reminders without the hidden flag; `test_todo_compaction.py`'s retained-request case checks only the history part, since the request is shown once as `<active_user_request>`.

## Reverted patch #76

**Patch #76 - Multi-file work-cycle prompt and spill synopsis (reverted)**

- Status: reverted after the 2026-08-31 canary benchmark regressed from 1/3
  passes to 0/3 and increased aggregate input from 1.23M to 1.51M tokens.
- Reason: the activation wording did not eliminate `describe_skill` calls,
  while one run stopped before producing its artifact and another entered a
  21-turn write-recovery loop. The structured `workspace_inspect` synopsis
  worked in isolation but did not produce a reliable end-to-end improvement.
- Revisit only with a narrower patch and a benchmark that passes repeatedly on
  the canary before fleet promotion.

## Reverted patch #77

**Patch #77 - Optional write-file narration (reverted)**

- Status: reverted after the 2026-08-31 canary benchmark matched the rollback
  pass rate (1/3) and increased aggregate input from 1.07M to 1.50M tokens.
- Reason: the schema regression test proved the narrow behavior, but all three
  canary writes supplied narration, so the patch was not exercised end to end.
  The 19-turn outlier instead repeated failed `str_replace` calls. There was no
  measured fleet-performance gain to justify carrying another fork patch.
- Revisit only with production-frequency evidence for omitted narration or a
  deterministic end-to-end scenario that demonstrates net improvement.

## Patch #78

**Patch #78 - Merge model profile and runtime constructor kwargs**

- Class: generic-upstreamable (restores the behavior from upstream fix
  616caa92 / #2017 that a later persistence merge silently overwrote).
- Intent: `create_chat_model()` previously expanded runtime kwargs and model
  profile settings separately into the provider constructor. A model with a
  `when_thinking_disabled.reasoning_effort` fallback therefore crashed before
  its first request whenever the Web UI also supplied `reasoning_effort`.
  Merge the dictionaries before expansion and let the explicit runtime value
  override the profile fallback.
- Files: `backend/packages/harness/deerflow/models/factory.py` (EDITED), model
  factory guide and root README (EDITED).
- Tests: `backend/tests/test_model_factory.py` reproduces the collision and
  verifies runtime precedence.
- Delete-when: upstream restores the merge-before-expansion behavior on the
  branch Argus next rebases onto.
- Upstream status: prior upstream fix regressed; send the regression test and
  restoration upstream.
- Sync 2026-09-23: RETIRED. Upstream #5403 pops the per-request
  `reasoning_effort` from kwargs and layers it into the profile settings, so a
  key never reaches the constructor twice. One precedence change comes with
  it: a `when_thinking_disabled.reasoning_effort` profile now wins over an
  explicit per-request effort when thinking is off (upstream: "user-provided
  disable settings take full precedence"). That matches what the Argus GLM
  profiles intend (they reason either way). `factory.py`,
  `test_model_factory.py` and `models/AGENTS.md` equal upstream; the README
  note is removed.

## Patch #88

**Patch #88 - Rings sharing: Internalize a thread or artifact from the chat header; shared threads render read-only in the viewer's own frontend**

- Class: argus-additive (new `core/sharing/` domain, new components and route; four small argus-edits: the shared-thread URL switch in `core/artifacts/utils.ts`, one button in each chat header, one action slot in the artifact detail toolbar and list card).
- Intent: A citizen shares a conversation or a produced file with every colleague from inside Atlas. The header gains an "Internalize" control (lucide `Landmark`, the temple: to the Agora) that opens a dialog with a preview (message counts, text size, files, secret/PII findings as a warning, tool results off by default), then POSTs to the Agora over the same-origin path `/api/shared-threads/mine/{tid}` (proxied by the Caddy edge; the gateway never sees these calls). The Agora stores a snapshot and hands back a stable link. A colleague opening that link lands on `/workspace/shared/[stack]/[thread_id]` on THEIR OWN stack, where this page fetches the snapshot (`GET /api/shared-threads/{stack}/{tid}`) and renders it with the real `MessageList` through a synthetic `BaseStream` (`core/sharing/snapshot.ts`), read-only: no input box, no regenerate/edit/branch, no sidecar. Artifacts travel under the synthetic thread id `shared:<stack>:<tid>`; one switch in `urlOfArtifact`/`resolveArtifactURL` routes every file, image and markdown link to `/api/shared-threads/{stack}/{tid}/files/<rel>`. The per-artifact action (`variant="detail"|"card"`) shares one produced file through `/api/shared-files/mine/{tid}`. The owner's gateway stays owner-gated at the edge: nothing here reads through another citizen's stack. An expired SSO surfaces as a redirect, not a 401, so `core/sharing/api.ts` reports any redirected or non-JSON answer as `session_expired` and the UI offers a reload.
- Files: `frontend/src/core/sharing/thread-id.ts` (NEW), `frontend/src/core/sharing/api.ts` (NEW), `frontend/src/core/sharing/snapshot.ts` (NEW), `frontend/src/core/sharing/hooks.ts` (NEW), `frontend/src/core/sharing/format.ts` (NEW), `frontend/src/components/workspace/internalize-trigger.tsx` (NEW), `frontend/src/components/workspace/internalize-dialog.tsx` (NEW), `frontend/src/components/workspace/artifacts/internalize-artifact-action.tsx` (NEW), `frontend/src/components/workspace/artifacts/internalize-file-dialog.tsx` (NEW), `frontend/src/components/workspace/shared/shared-thread-page.tsx` (NEW), `frontend/src/app/workspace/shared/[stack]/[thread_id]/layout.tsx` (NEW), `frontend/src/app/workspace/shared/[stack]/[thread_id]/page.tsx` (NEW), `frontend/src/core/artifacts/utils.ts` (EDITED, shared-thread URL switch), `frontend/src/components/workspace/artifacts/artifact-file-detail.tsx` (EDITED, +action, read-only when shared), `frontend/src/components/workspace/artifacts/artifact-file-list.tsx` (EDITED, +card action), `frontend/src/components/workspace/chats/chat-page.tsx` (EDITED, +header button), `frontend/src/app/workspace/agents/[agent_name]/chats/[thread_id]/page.tsx` (EDITED, +header button), `frontend/src/core/i18n/locales/{types,en-US,zh-CN}.ts` (EDITED, `sharing` section).
- Directory notes (`frontend/AGENTS.md` carried them until 2026-10-25; upstream's file now sits within bytes of its budget, so they live here): the route `/workspace/shared/[stack]/[thread_id]` is a colleague's shared conversation, rendered read-only from an Agora snapshot; the domain `core/sharing/` internalizes a thread or file through the Agora and holds the shared-thread snapshots.
- Tests: `frontend/tests/unit/core/sharing/{thread-id,api,snapshot}.test.ts` (NEW), `frontend/tests/unit/core/artifacts/utils.test.ts` (EDITED, shared URL switch), `frontend/tests/unit/components/workspace/internalize-trigger.dom.test.tsx` (NEW), `frontend/tests/unit/components/workspace/shared/shared-thread-page.dom.test.tsx` (NEW), `frontend/tests/unit/fixtures/shared-thread-snapshot.json` (NEW), `frontend/tests/e2e/argus-chat-header.spec.ts` (header shows the icon-only Internalize; was `workspace-simplification.spec.ts`).
- Delete-when: the Agora share API (`/api/shared-threads`, `/api/shared-files`) is retired. Not upstreamable: the transport and the snapshot contract are Argus-specific.
- Upstream status: n/a (Argus integration).
- Sync 2026-10-10: combined with upstream's truncated/still-loading guards in `artifact-file-detail.tsx`; upstream's editing DOM test mocks `InternalizeArtifactAction`.
- Sync 2026-10-25: kept. `core/artifacts/utils.ts` unions the imports (upstream's `extractPresentFilesFromMessage` plus our `sharing/thread-id`); upstream's new resolvers (#7356 relative message links, #6827 markdown preview images) go through `urlOfArtifact`/`resolveMarkdownArtifactURL`, so the shared-thread switch covers them. The header Internalize trigger is re-applied on both chat pages. `shared-thread-page.dom.test.tsx` wraps the page in `ArtifactDraftsProvider` (upstream #6700 mounts it in the root layout, so production is fine) and uses upstream's static `FlipDisplay` test helper (Motion's animation cancel rejects under happy-dom 21). The `frontend/AGENTS.md` route and domain mentions moved into this section (see Directory notes).
- Sync 2026-11-21: the i18n namespace of this patch is `agoraSharing`; upstream #8211 took `sharing` for conversation share links. `artifact-file-save-race.dom.test.tsx` (upstream) gets a `ThreadContext` in its mock, which `InternalizeArtifactAction` reads.

## Patch #89

**Patch #89 - UI round 2: star brand mark, Agora sidebar link, artifact header room, inline artifact viewing (sandboxed active content), lock/people share state glyphs**

- Class: argus-edit (small edits to existing upstream components and one gateway router; one new tiny component).
- Intent: the owner's second review of the Atlas UI. (1) The collapsed sidebar mark stays "DF" and the expanded header keeps "DeerFlow" (reverted in patch #89 follow-up per owner preference); the hover swap to `SidebarTrigger` is unchanged. (2) The sidebar gains an external "Agora" item after Chronos, linking to `https://agora.acro.surfly.com/knowledge` in a new tab, same anchor shape as Chronos. (3) The artifact detail header stops fighting over its row: the title column is `min-w-0` and truncates (the file `Select` trigger is capped at `max-w-60`), the actions column and `ArtifactActions` are `shrink-0`; the artifact list card's Internalize action is icon-only (label in the tooltip and `aria-label`) so the filename keeps its room. (4) "Open in new window" and the share dialog's "Open link" show the file instead of downloading it: the gateway artifacts route now serves `text/*` types Chrome cannot render inline (`text/markdown`, `text/csv`, ...) as `text/plain; charset=utf-8` when `download` is not set, and serves active content (HTML, XHTML, SVG) inline with `Content-Security-Policy: sandbox allow-scripts` and `X-Content-Type-Options: nosniff` instead of forcing an attachment; the sandbox directive without `allow-same-origin` puts the document in an opaque origin, which is the containment the attachment stood in for (upstream's 2026 stance was "active content is always downloaded"). `download=true` keeps the real media type and the attachment. The same policy applies to `.skill` archive members. (5) The Internalize control shows its state: `ShareStateIcon` / `shareStateGlyph(shared)` in `components/workspace/share-state-icon.tsx` draws a lock (`LockIcon`, muted) while the thread or file is private and people (`UsersIcon`, `text-primary`) once it is shared with the company, replacing the temple glyph of patch #88 in both the thread header trigger and the artifact action; the accessible name and tooltip stay "Internalize" vs "Shared with colleagues", and the svg carries `data-shared`.
- Files: `frontend/src/components/workspace/share-state-icon.tsx` (NEW, lock/people state glyphs), `frontend/src/components/workspace/workspace-nav-chat-list.tsx` (EDITED, Agora item), `frontend/src/components/workspace/artifacts/artifact-file-detail.tsx` (EDITED, header room), `frontend/src/components/workspace/artifacts/internalize-artifact-action.tsx` (EDITED, icon-only card variant, glyph seam), `frontend/src/components/workspace/internalize-trigger.tsx` (EDITED, glyph seam), `backend/app/gateway/routers/artifacts.py` (EDITED, inline viewing policy).
- Tests: `backend/tests/test_artifacts_router.py` (EDITED: active content inline with the sandbox CSP, `download=true` still an attachment, markdown and csv as plain text inline, css kept), `frontend/tests/unit/components/workspace/workspace-nav-chat-list.dom.test.tsx` (NEW), `frontend/tests/unit/components/workspace/artifacts/internalize-artifact-action.dom.test.tsx` (NEW), `frontend/tests/unit/components/workspace/share-state-icon.dom.test.tsx` (NEW).
- Delete-when: the brand mark, the Agora link and the sharing controls are Argus-specific and stay with the fork; the inline viewing policy could be offered upstream (an opt-in "sandboxed inline active content" setting) and dropped here if upstream adopts it.
- Upstream status: n/a for the Atlas UI; the artifacts route change is upstreamable as a proposal.
- Sync 2026-09-11: kept and merged with upstream #4864: both `FileResponse` branches now carry the SHA-256 ETag; inline active content keeps the CSP sandbox headers. Upstream's `test_get_artifact_large_active_content_skips_etag` adapted (attachment -> inline plus CSP, still no ETag); our inline test also asserts the ETag.
- Sync 2026-09-23: upstream now forces every active type to an attachment and widened the classifier (`deerflow.utils.text_detection._is_active_content_mime_type`: any `+xml`, `text/xml`, `application/xml`, `text/xsl`, Windows `image/svg`). We adopt the classifier and keep the sandboxed-inline rendering; `text/xml` left `INLINE_TEXT_MIME_TYPES`. This closes a gap: before, `.xml` was served inline WITHOUT the CSP sandbox. Upstream's XML attachment tests assert the sandbox instead.
- Sync 2026-10-25: THINNED. Every `data-testid="brand-mark"` is dropped (the star mark itself was reverted earlier, so only test ids were left): `components/workspace/workspace-header.tsx` is upstream's again (zero diff, with #7198's `isMobile`) and `tests/unit/components/workspace/workspace-header.dom.test.tsx` is deleted. Kept: the Agora link, artifact header room, share glyphs and the sandboxed inline route.
- Sync 2026-12-12: part (3), header room, RETIRED onto upstream #8793 (container-query grid, wrap and truncate in `artifact-file-detail.tsx`); the Agora link, share glyphs and the sandboxed inline route stay.

## Patch #81

**Patch #81 - Bash inspection/execution command classification library**

- Class: argus-additive (new module) with a small argus-edit (sandbox_audit import swap).
- Intent: Move quote- and heredoc-aware shell compound-command splitting helpers out of
  `SandboxAuditMiddleware` into a neutral location `deerflow.sandbox.command_classify`,
  and introduce `classify_bash_command` to classify bash commands as pure-read ("inspection")
  versus state-modifying ("execution") or "unknown" (empty/whitespace). This enables efficiency
  steering and loop-detection/progress-tracking heuristics (follow-up patch #82) without
  importing from `deerflow.agents.middlewares`.
- Files: `backend/packages/harness/deerflow/sandbox/command_classify.py`
  (NEW: `split_compound_command`, `classify_bash_command`, and helpers),
  `backend/packages/harness/deerflow/agents/middlewares/sandbox_audit_middleware.py`
  (EDITED: import `split_compound_command` from `deerflow.sandbox.command_classify`),
  `backend/packages/harness/deerflow/sandbox/AGENTS.md` (EDITED: documentation),
  `backend/packages/harness/deerflow/agents/middlewares/AGENTS.md` (EDITED: documentation).
- Tests: `backend/tests/test_command_classify.py` (new unit tests covering splitting,
  fail-closed/fail-open behaviors, pure-read binaries, sed/sort/find mutating flags, redirection
  sinks/exceptions, git inspection subcommands, env prefixes, and pipelines);
  `backend/tests/test_sandbox_audit_middleware.py` (267 existing tests pass unchanged).
- Delete-when: upstream grows an equivalent shared shell-classification helper.
- Upstream status: none sent yet.

## Patch #82

**Patch #82 - Bash inspection wiring for ToolProgress streak and loop-detection Layer 2**

- Class: config-expressed
- Intent: Wire bash command classification (`deerflow.sandbox.command_classify`, patch #81)
  into `ToolProgressMiddleware` and `LoopDetectionMiddleware` to eliminate efficiency blindspots
  where micro-peeking loops through `bash` evade read/write streak accounting and per-tool frequency caps.
  Config-gated off by default to maintain byte-identical upstream behavior.
- Files:
  `backend/packages/harness/deerflow/config/tool_progress_config.py` (EDITED: `bash_inspection_counts_as_read` field),
  `backend/packages/harness/deerflow/agents/middlewares/tool_progress_middleware.py` (EDITED: wire bash inspection to advance read_only_streak),
  `backend/packages/harness/deerflow/config/loop_detection_config.py` (EDITED: document subcategory override keys),
  `backend/packages/harness/deerflow/agents/middlewares/loop_detection_middleware.py` (EDITED: Layer-2 subcategory tracking and steering messages),
  `backend/packages/harness/deerflow/agents/middlewares/AGENTS.md` (EDITED: entries 12 and 28 documentation),
  `config.example.yaml` (EDITED: commented-out example configuration for both knobs).
- Tests:
  `backend/tests/test_tool_progress_middleware.py` (added unit tests for flag off/on, inspection vs execution bash, failed commands, non-bash tools, JSON-string args);
  `backend/tests/test_loop_detection_middleware.py` (added unit tests for default config no-op, subcategory warn/hard-stop without window dilution, execution ignore, mixed streams, warn-once semantics, LRU eviction and reset cleanup);
  `backend/tests/test_loop_detection_config.py` (added test for subcategory override validation).
- Delete-when: upstream adopts unified shell command classification and efficiency tracking for shell inspection.
- Upstream status: none sent yet.
- Sync 2026-09-11: kept; state keyed by upstream's `(thread_id, run_id)` scope key; the dead `_bash_subcategory` helper (superseded by `_bash_classify` since #83, no references) was dropped.
- 2026-10-26 (decision d7, fleet rollout in waves): each efficiency hint is recorded as `middleware:tool_progress` with action `efficiency_hint` (`hint`, `streak` or `total_tool_calls`, `threshold`, `tool_name`, and `bash_inspections_in_streak`, which says whether a read-streak hint needed this patch to fire). The hints are injected into the model input and stored nowhere else, so without the event the rollout could not be judged. Counts only, no tool content (`test_efficiency_hints_are_recorded_with_the_bash_share_of_the_streak`).
- Sync 2026-11-21: THINNED: the loop-detection half is gone with upstream #8248 (no frequency stop left to steer). The ToolProgress half stays. A `bash.inspection` key in `tool_freq_overrides` still loads and is ignored.
- Sync 2026-12-29: upstream's tool-progress hints became (source, text) pairs that a recovering tool withdraws. The phase hints are queued under their own source, `__run_efficiency__`, so only a new run clears them; `_queue_assessment` is gone.

## Patch #83

**Patch #83 - Truthful meta-classify for wrapper errors; bash.inspection reset semantics**

- Class: config-expressed
- Intent: Fix two production defects observed during the patch #82 canary:
  1. `tool_result_meta.py`: narrow error classification on tool-wrapper errors (`Error invoking tool '...' with kwargs {...} with error:`)
     to the trailing error text only, preventing echoed kwargs (e.g. file content containing `disabled`) from poisoning classification into false terminal blocks.
  2. `loop_detection_middleware.py`: trim subcategory history deque to the subcategory's own hard limit rather than the inflated global window,
     clear the subcategory counter when its hard stop fires, and reset the subcategory counter upon write progress (`write_file`, `str_replace`, or execution `bash`).
- Files:
  `backend/packages/harness/deerflow/agents/middlewares/tool_result_meta.py` (EDITED: narrow error classification on tool wrapper messages),
  `backend/packages/harness/deerflow/agents/middlewares/loop_detection_middleware.py` (EDITED: subcategory own-limit trimming, hard-stop reset, and write-progress reset),
  `backend/packages/harness/deerflow/agents/middlewares/AGENTS.md` (EDITED: entry 28 reset and trim semantics),
  `config.example.yaml` (EDITED: comment notes on bash.inspection reset and trim semantics).
- Tests:
  `backend/tests/test_tool_result_meta.py` (added regression tests for echoed kwargs poisoning, nested wrapper delimiters, genuine config errors in trailing text, non-wrapper fallback, CRLF tolerance);
  `backend/tests/test_loop_detection_middleware.py` (added tests for write progress resetting subcat counter, pure inspection hard stop, hard stop resetting counter, subcategory deque trimming to own limit, dotted MCP override window inflation, empty bash command write progress avoidance).
- Delete-when: upstream adopts structured error classification and subcategory frequency window decay.
- Upstream status: none sent yet.
- Sync 2026-09-11: kept (`_clear_subcategory_locked(scope_key)`, own-limit trimming, resets); the `tool_result_meta.py` half auto-merged next to upstream's new `subagent_status` block.
- Sync 2026-11-21: THINNED: the wrapper-error half is gone with upstream #7986 (no classification by words), and the loop half with #8248.
- Sync 2026-11-28: RETIRED. Nothing of it was left in the code after 2026-11-21; its comment and the `bash.inspection` example (a key that loads and is ignored, see #82) leave `config.example.yaml`.

## Patch #84

**Patch #84 - SandboxAudit: redact credentials and hard-cap the audited command**

- Class: argus-edit (security hardening of upstream middleware; generic,
  upstreamable as-is).
- Intent: `SandboxAuditMiddleware._write_audit` logged the full bash command
  at INFO, verbatim, on every call; it truncated to 200 chars only for the
  `block` verdict. Citizens write heredocs with credentials inline
  (`TOKEN = "..."`, `KEY = "ak_..."`), so on 2026-08-18 (atlas-sasha, a
  Recruitee API token) and 2026-08-26 (atlas-nicholas, a Webfuse
  session-mcp key) live secrets went into the systemd journal, the nightly
  Cerberus hostscan dump, `cerberus_log_fingerprints.sample_context`, and the
  Cerberus `/logs` page readable by every @surfly.com account. Changes:
  1. `_redact_secrets()`: replaces credential-shaped spans with
     `<redacted:KIND>` before the line is formatted. Known prefixes
     (OpenAI/OpenRouter `sk-`, Webfuse `ak_`, GitHub, Slack, AWS, Google),
     JWTs, Telegram bot tokens, PEM private keys, `Bearer <token>`,
     `user:password@` in URLs, and `NAME = "value"` assignments for the
     names agents actually use (token, key, api_key, secret, password,
     authorization, cookie, ...). Prose after those words ("password
     authentication failed", "token: expired") is left alone. Idempotent.
  2. Redaction runs BEFORE truncation, so a secret is never kept just
     because it sat inside the first 200 characters of a blocked command.
  3. `_AUDIT_COMMAND_HARD_LIMIT = 1000`: every audited command is capped,
     not only blocked ones. The audit line is persisted on the host by the
     journal and copied nightly; a 4 KB heredoc per bash call was 4 KB of
     agent-authored text on disk each time.
  Cerberus grew the matching backstop the same day (acropolis PR #187:
  `src/redact.py`, `secret_in_logs` finding, migration 007 scrub), but the
  journal itself is only clean if this line is.
- Files: `backend/packages/harness/deerflow/agents/middlewares/sandbox_audit_middleware.py` (EDITED)
- Tests: `backend/tests/test_sandbox_audit_middleware.py` (EDITED,
  +`TestAuditRedaction`, 6 cases incl. caplog assertions that the logged
  line never contains the value and is capped without `truncate=True`)
- Delete-when: upstream redacts or stops logging the command body in the
  sandbox audit record.
- Upstream status: none sent (strong PR candidate; security fix with no
  behavioral change to the tool call itself).
- Sync 2026-10-25: kept. Classification still runs on the whole raw command (`_validate_input`'s cap rejects, never truncates; then `_classify_command`; then `_write_audit` redacts and caps only the log line). New pin `test_redaction_and_log_cap_never_reach_the_verdict`: upstream's new block patterns (#7290 `bash <(curl ...)`, #7247 `. $(curl ...)`, #6689's fork-bomb shape), each after a redactable secret and past the 1,000-character log cap under a 25,000 cap, still block.

## Patch #85

**Patch #85 - Config-gated line-numbered code outline in tool output synopsis**

- Class: config-expressed (tool_output_config.py knobs gate outline rendering; default OFF keeps legacy behavior byte-identical).
- Intent: When a tool returns oversized code (> `code_outline_min_lines`, default 300), models often lack a structural map of the file and fall into repetitive search/grep loops looking for inline or nested implementations (e.g. 14 identical `grep` calls chasing inline DOM creation). When `code_outline_enabled` is set to true, `_summarize_code` generates a line-numbered outline of top-level functions, classes, and exported/const declarations (`{name} [lines {start}-{end}]`) capped at 40 symbols, and `render_tool_output_preview` appends a range-reading steering instruction for the model.
- Files: `backend/packages/harness/deerflow/config/tool_output_config.py` (EDITED),
  `backend/packages/harness/deerflow/agents/middlewares/tool_output_synopsis.py` (EDITED),
  `backend/packages/harness/deerflow/agents/middlewares/tool_output_budget_middleware.py` (EDITED),
  `backend/packages/harness/deerflow/agents/lead_agent/prompt.py` (EDITED),
  `backend/packages/harness/deerflow/agents/middlewares/AGENTS.md` (EDITED),
  `config.example.yaml` (EDITED)
- Tests: `backend/tests/test_tool_output_synopsis.py` (NEW, 10 cases covering incident regression, gate ON/OFF, thresholding, line-number accuracy, symbol caps, JS syntax variations, and middleware wiring).
- Delete-when: upstream adopts structured line-numbered code summaries or an AST-based outline in tool output previews.
- Upstream status: none sent yet (PR candidate).

## Patch #86

**Patch #86 - Digest-only config-change detection so no-op rewrites don't stall run completion**

- Class: argus-edit (changes the staleness predicate in the shared config-signature helper and its two call sites).
- Intent: A run's answer finished streaming in ~12s but the turn stayed "in progress" ~60s longer (2026-09-04 incident). The MCP/extensions-config staleness check compared the full `(mtime, size, sha256)` signature tuple, so a byte-identical `git reset --hard` by the fork-sync daemon (same commit, remount, `cp -p`) bumped mtime and falsely invalidated the cache, firing a synchronous re-discovery of every MCP server inside the observing run's completion path. New `signatures_differ` compares only the sha256 digest (ignoring mtime/size) and fails soft on missing digests, so no-op rewrites no longer trigger a reload while real content edits (same-second, backward-mtime, same-length swaps) still do.
- Files (since the MCP half retired on 2026-10-10): `backend/packages/harness/deerflow/config/file_signature.py` (EDITED),
  `backend/packages/harness/deerflow/config/app_config.py` (EDITED),
  `backend/packages/harness/deerflow/config/AGENTS.md` (EDITED)
- Tests: `backend/tests/test_file_signature.py` (EDITED, +2 cases: no-op rewrite + digest-only contract), `backend/tests/test_mcp_cache.py` (EDITED, +2 cases: forward/backward-mtime no-op rewrite not stale; kept as regression guards for the 2026-09-04 stall on upstream's MCP-slice comparison).
- Delete-when: upstream makes config-change detection content-digest-based instead of mtime/signature-tuple-based.
- Upstream status: none sent yet (PR candidate).
- Sync 2026-09-11: kept (`_signatures_differ` in `cache._is_cache_stale` and `app_config.get_app_config`).
- Sync 2026-10-10: MCP half retired with #87 (`mcp/cache.py` no longer calls `signatures_differ`). The `app_config` half stays: upstream still compares the whole signature tuple there; the reload check is our digest-only comparison plus upstream's new reload when the extensions instance changes.
- Sync 2026-10-25: the digest predicate (`_signatures_differ`) is re-applied on upstream #7092's locked, re-indented `get_app_config`, in both the reload decision and the content-change branch. No MCP code remains in this patch: the two `test_mcp_cache.py` cases (`test_noop_rewrite_same_content_is_not_stale`, `test_noop_rewrite_same_content_backward_mtime_is_not_stale`) pass unchanged on upstream's MCP-slice comparison and stay as regression guards; their docstring now says "The MCP-slice comparison". `mcp/cache.py` and `mcp/AGENTS.md` left the Files line.

## Patch #87

**Patch #87 - Async MCP cache refresh so config changes never stall run completion**

- Class: argus-edit (changes the MCP tools cache invalidation/refresh path; stacks on #86).
- Intent: Removes the remaining blocking path #86 did not cover. When a tool list is already cached and the extensions config genuinely changes, `get_cached_mcp_tools()` now serves the current tools immediately and schedules a single shared background refresh (`initialize_mcp_tools(force=True)`) that atomically swaps cache + recorded signature on success, instead of re-discovering every MCP server synchronously in the caller's (often a run-completion) path. Cold start (nothing cached) stays synchronous — the agent can't be built without tools; the Gateway writer path (`PUT/PATCH /api/mcp/config`) keeps its synchronous reset+reload so a user who edits config then messages still gets fresh tools. A failed background refresh preserves in-memory tools and marks the cache uninitialized so the next call retries.
- Files: `backend/packages/harness/deerflow/mcp/cache.py` (EDITED),
  `backend/packages/harness/deerflow/mcp/AGENTS.md` (EDITED)
- Tests: `backend/tests/test_mcp_cache.py` (EDITED, +2 cases: stale-with-cache serves stale synchronously + refreshes in background; failed background refresh keeps serving old tools + retries).
- Delete-when: upstream moves MCP tool re-discovery off the synchronous agent-construction path (background/stale-while-revalidate).
- Upstream status: none sent yet (PR candidate).
- Sync 2026-09-11: re-expressed. Upstream replaced the asyncio lock with a cross-loop `threading.Condition` plus generation counter and retires the session pool on every invalidation. Ours is now `_schedule_background_refresh_locked()` + `_refresh_mcp_tools_in_background()`, called from `get_cached_mcp_tools` under `_init_lock` only when tools are already cached AND a loop is running; the refresh retires the pool before discovery (wrappers bind the pool at build time) and closes it after the swap, honours `_cache_generation`/`_initializing_generation` (a mid-refresh reset wins), and on failure keeps the old tools while marking the cache uninitialized. `initialize_mcp_tools()` no longer has a `force` flag. Known limit: the retired pool is closed in `finally` even when the refresh fails, which drops idle sessions (wrappers recreate them on demand) rather than breaking tools.
- Sync 2026-10-10: RETIRED. Upstream's selective MCP reconciliation compares only the MCP part of the config, so the byte-identical rewrite that caused the 2026-09-04 stall keeps cached tools and sessions without rediscovery. Cost: a real MCP config change made outside the Gateway API rediscovers synchronously in the next caller again. Re-expressing the background refresh would serve tools from a pool upstream may already have retired.
- Sync 2026-10-25: its last trace, `cache_module._background_refresh_task = None` in the `test_mcp_cache.py` `cache_globals` fixture (an attribute no code reads), is removed; upstream's `reset_session_pool()` fixture line takes that slot.

## Patch #90

**Patch #90 - Re-register a store-mapped thread the Gateway registry no longer knows**

- Class: generic-upstreamable (the channel store trusting a thread id the Gateway has lost is upstream's data model, not an Argus addition).
- Intent: The channel store (`data/channels/store.json`) and the Gateway thread registry (`threads_meta`) are separate stores, and the manager trusted the mapping blindly. When the registry is rebuilt or moved, every mapped conversation points at a thread the Gateway 404s on and every inbound message fails with `NotFoundError` forever. That is exactly what the 2026-08-27 `database.backend=postgres` switch did: it started from an empty `threads_meta`, and 20 of 20 Telegram chats were dead while every gateway reported healthy. `_ensure_thread_registered()` now verifies a store-mapped thread once per manager lifetime and, if the Gateway does not know it, re-creates it under the SAME id -- the checkpointer keys history by `thread_id`, so the conversation continues rather than restarting. A `ConflictError` means a concurrent message won the race and the id is valid again. Only an outright refusal falls back to a fresh thread and rewrites the mapping, and a transient verification error keeps the mapping rather than splitting the conversation.
- Files: `backend/app/channels/manager.py` (EDITED)
- Tests: `backend/tests/test_channels.py` (EDITED, +2 cases: `test_get_or_create_thread_reregisters_mapped_thread_missing_from_registry` (unknown thread re-created under the same id) and `test_get_or_create_thread_keeps_mapping_when_gateway_verification_fails` (a transient verification error keeps the stored mapping rather than splitting the conversation)). Not covered: the `ConflictError` race branch and the fresh-thread fallback when re-registration is refused outright -- both are fail-safe directions, but a sync that touches this method should add them rather than assume they are exercised.
- Delete-when: upstream makes the Gateway create a thread row on demand for an id a channel already maps, or gives the channel store a registry-backed lookup that cannot go stale.
- Upstream status: none sent yet (clean PR candidate -- the failure mode needs no Argus context).
- Sync 2026-09-11: kept; `_ensure_thread_registered` now runs alongside upstream's `_load_thread_agent` (two `threads.get` per thread on first sight). `ConflictError` and fresh-thread branches remain untested.

## Patch #92

**Patch #92 - Per-subagent `thinking_enabled` opt-in**

- Class: argus-additive (a new optional config field; the default path is byte-identical to upstream).
- Intent: `SubagentExecutor._create_agent` hardcoded `thinking_enabled=False`, so a reasoning-heavy worker (for example a local build agent) could not be tried without changing every existing subagent at once. Adds `thinking_enabled: bool | None` to `SubagentConfig`, `subagents.custom_agents.<name>`, and `subagents.agents.<name>` overrides. `None` preserves the historical default (off); an explicit `true` is honored only when the resolved model profile advertises `supports_thinking` (the model factory already ignores it otherwise). Resolution lives in `resolve_subagent_thinking` and is threaded into both `create_chat_model(...)` and the agent-assembly descriptor so the recorded descriptor matches the model that ran. A per-agent override beats the custom agent's own value.
- Files: `backend/packages/harness/deerflow/subagents/config.py` (EDITED),
  `backend/packages/harness/deerflow/subagents/executor.py` (EDITED),
  `backend/packages/harness/deerflow/subagents/registry.py` (EDITED),
  `backend/packages/harness/deerflow/config/subagents_config.py` (EDITED),
  `backend/docs/CONFIGURATION.md` (EDITED),
  `config.example.yaml` (EDITED, commented example field only; `config_version`
  is upstream's counter and is deliberately NOT bumped).
- Tests: `backend/tests/test_subagent_thinking_config.py` (NEW: resolution helper, config surface, registry plumbing, override precedence), `backend/tests/test_subagent_executor.py` (EDITED, +1 case: opt-in reaches `create_chat_model`; default stays off). Full `test_subagent_executor.py` (145), `test_subagent_timeout_config.py` + `test_managed_subagent_registry.py` (71), and `test_config_version.py`/`test_verification_config.py`/`test_subagents_router.py`/`test_app_config_reload.py` (59) pass.
- Delete-when: upstream exposes per-subagent thinking/reasoning controls; then re-express on their field.
- Upstream status: none sent yet (clean additive PR candidate).
- Sync 2026-11-21: RETIRED. Upstream #7668 carries `thinking_enabled` and `reasoning_effort` on `SubagentConfig`, custom agents, per-agent overrides and managed definitions. The fork fields, `get_thinking_for` and `resolve_subagent_thinking` are deleted; `test_subagent_thinking_config.py` is upstream's. One difference: an unset value now means the model's own default through upstream's reasoning contract, where the fork forced thinking off.

## Patch #93

**Patch #93 - Declared operation receipts (lossless MCP `isError` for operation/1 tools)** (until 2026-10-25 also periodic MCP schema discovery, retired by decision d3)

- Class: generic-upstreamable.
- Problem: structured `isError` details were discarded by the MCP adapter, and
  JSON operation failures or pending writes could acquire success receipts.
- Changes: opt-in `operation/1` result interpretation; lossless MCP error
  interceptor for ordinary tools; two identical invalid submissions per user
  turn before a local stop. Model-visible catalog hashes include
  result-contract metadata. Durable task drivers keep their existing separate
  lifecycle.
- Files: `backend/packages/harness/deerflow/tools/operation_result.py` (NEW),
  `backend/packages/harness/deerflow/mcp/tools.py` (EDITED),
  `backend/packages/harness/deerflow/agents/middlewares/tool_error_handling_middleware.py`
  (EDITED: `stamp_operation` before skill-read stamping, `repeated_invalid_call`
  gate, `release_policy_parameters`),
  `backend/packages/harness/deerflow/tools/builtins/tool_search.py` (EDITED,
  1 line: the `DeferredToolCatalog.hash` "contract" key),
  `backend/packages/harness/deerflow/mcp/AGENTS.md`,
  `backend/packages/harness/deerflow/tools/AGENTS.md` ("Operation receipts"),
  `backend/README.md` ("Declared operation receipts").
- Tests: `backend/tests/test_operation_result_contract.py` (including real
  adapters and compiled ToolNode), `backend/tests/test_mcp_custom_interceptors.py`
  (adapted), frontend `message-group.test.ts` and `message-merge.test.ts`
  (failed-call -> repaired-call -> final-answer replay; no frontend behavior
  change was needed).
- Delete-when: upstream keeps `structuredContent` on MCP `isError` results and
  supports a producer-declared operation-result contract with a bounded
  identical-invalid-call stop.
- Sync 2026-10-25: split by decision d3 (adopt upstream's per-server MCP discovery: 3343522fa #6734 `get_mcp_tools_by_server`/`ServerDiscoveryResult`, eadc1e230 #6795 per-server `_server_tool_cache` with selective eviction and atomic publication, 44a896cc1 #6900 active calls survive session eviction). Catalog half DROPPED: `ToolCatalog(list)` and `failed_servers` (`tools.py`), the whole-cache swap `_refresh_catalog`, `_schedule_catalog_refresh_locked`, `_catalog_refresh_after`, `_catalog_refreshing`, the TTL hook in `get_cached_mcp_tools` and its stamp in `initialize_mcp_tools` (`cache.py`, now byte-identical to upstream), and the tests `test_catalog_refresh_replaces_schemas_and_preserves_failed_servers`, `test_catalog_refresh_discards_result_after_reset`, `test_catalog_refresh_exception_keeps_last_good_snapshot`, `test_catalog_ttl_coalesces_discovery_and_keeps_live_sessions`. No config key to keep (the intervals were hardcoded). Receipt half re-expressed per server (about 12 lines in `tools.py`): `_prepare_server_client` builds a per-server `operation_declarations` set and prepends `preserve_operation_errors(operation_declarations)` to THAT server's interceptor chain (outermost, so configured `mcpInterceptors` still see the raw `CallToolResult`); the set rides `_PreparedServerClient` and `_RawServerDiscovery.operation_declarations` (both default to an empty set, so upstream's direct constructors keep working), and `_wrap_discovered_server_tools` records each name-valid tool whose metadata declares `operation/1`. A reused `ServerDiscoveryResult` keeps its own interceptor and set, so cache reuse cannot separate a tool from its declarations; upstream's interceptor-chain fence compares config paths only. Our old discovery logging (`f"...{e}"`, `exc_info=True`, which could print a resolved-credential URL) is gone; upstream's type-name-only logging stands. Tests: `test_operation_result_contract.py::test_per_server_discovery_binds_declared_tools_to_that_servers_interceptor` (new, mutation-checked); `test_mcp_custom_interceptors.py` keeps `_get_interceptors` (strips our index 0) and adapts upstream's `test_custom_interceptor_builder_runs_once_per_enabled_server`. `mcp/AGENTS.md`'s "Catalog refresh" paragraph became a three-line "Operation errors" pointer; `backend/README.md` says catalogs follow upstream's discovery cache. Behaviour change (fleet MCP servers are all HTTP: kb-api, codesearch, atlas-mcp): a server that is down when discovery runs (gateway start, MCP config edit, `POST /api/mcp/cache/reset`, a shared reset marker) has its tools missing from the bound tools and the deferred catalog in every run on that gateway process until the next re-initialization (config change, admin reset, restart); before, the background refresh brought them back within about 5 minutes. A server that goes down after its tools were published keeps them listed and calls fail at call time until it is back. Remote schema changes without a config change need a reset, restart or config change (upstream's documented contract). Zero-carry mitigation, Argus side: call the stack's `POST /api/mcp/cache/reset` after kb-api, codesearch or atlas-mcp restarts.
- Sync 2026-12-12: `preserve_operation_errors` stays outermost, outside upstream #8928's `_structured_only_text_interceptor`; the two act on disjoint results (`isError` versus not). The operation-receipts note in `tools/AGENTS.md` shrinks to five lines (6 KiB guidance budget).

## Patch #94

**Patch #94 - Loop-detection frequency warning is a checkpoint, not a stop order**

- Class: argus-edit (one message constant in upstream's middleware plus the
  `hard_limit` it formats in); generic-upstreamable.
- Intent: Layer 2's warning said "Stop calling tools and produce your final
  answer now". Models obey it, so `tool_freq_overrides.<tool>.warn` was the
  real ceiling and `hard_limit` was never reached: deep research on
  atlas-nicholas stopped at exactly 4 web searches per researcher with
  `warn: 4 / hard_limit: 12`, then at exactly 12 with `warn: 12 / hard_limit:
  30` (thread 0d59647c, 2026-09-24). The warning now asks the model to take
  stock, continue only for gaps it can name, change approach if calls stopped
  adding information, and states the force-stop count. The hard stop is
  unchanged and still enforces the ceiling. The identical-call warnings and
  the #82 subcategory messages are unchanged.
- Files: `backend/packages/harness/deerflow/agents/middlewares/loop_detection_middleware.py` (EDITED)
- Tests: `backend/tests/test_loop_detection_middleware.py`
  (`test_freq_warn_is_a_checkpoint_not_a_stop_order`,
  `test_freq_warning_names_the_looping_tool_and_allows_saving`,
  `test_frequency_warning_on_a_writer_asks_to_save_without_stopping_it`)
- Delete-when: upstream's frequency warning stops ordering a final answer, or
  upstream makes the warning text configurable.
- Sync 2026-10-25: re-expressed onto upstream #6804 (80a71b090). `_TOOL_FREQ_WARNING_MSG` keeps our checkpoint wording and `{hard_limit}` and folds in upstream's save-first clause ("If your task asks you to save results to a file, write what you have collected so far to that file first, with a file-writing tool such as write_file; if a read-before-write check blocks the save, read the target file and retry the save once."); it orders neither a stop nor a wrap-up. Upstream's own `_TOOL_FREQ_WARNING_MSG` ("Stop calling X and wrap up now" plus `_WRAP_UP_INSTRUCTIONS`) had auto-merged BELOW the conflict and would have silently overridden ours; it is removed. `_WRAP_UP_INSTRUCTIONS` and `_WARNING_MSG` are byte-identical to upstream. Upstream's `TestWarningLetsAgentSaveResultsFirst` is reconciled: `test_freq_warning_names_the_looping_tool_and_allows_saving` asserts the checkpoint (tool, force-stop count, no "Stop calling"/"wrap up", the save clause before the force-stop), the read-before-write test checks ordering against the force-stop sentence for the frequency layer, the looping-writer test runs for the hash layer only, and new `test_frequency_warning_on_a_writer_asks_to_save_without_stopping_it` covers the frequency layer.
- Sync 2026-11-21: RETIRED. Upstream #8248: the frequency layer logs a metric and never warns or stops, so there is no warning left to reword.

## Patch #95

**Patch #95 - `capability_center.enabled` hides the Capability Center**

- Class: argus-additive (new config model and feature field; two small
  frontend edits); config-expressed, upstream default unchanged (shown).
- Intent: on Argus stacks the MCP config is rendered from the fork on every
  deploy and mounted read-only, so the Capability Center offers setup a user
  cannot keep. Stacks set `capability_center.enabled: false`; `/api/features`
  reports it per request (config hot-reload) and the frontend hides the
  sidebar entry and sends a deep link to `/workspace/capabilities` back to
  chats. An older gateway that does not report the field reads as shown. The
  entry is hidden while `/api/features` loads or fails, so it never flashes.
  Presentation only: the capabilities, plugins and managed-models routes keep
  their own gates.
- Files: `backend/packages/harness/deerflow/config/capability_center_config.py` (NEW),
  `backend/packages/harness/deerflow/config/app_config.py` (EDITED, one field),
  `backend/app/gateway/routers/features.py` (EDITED),
  `frontend/src/core/features/{api,hooks}.ts` (EDITED),
  `frontend/src/components/workspace/workspace-nav-chat-list.tsx` (EDITED),
  `frontend/src/components/workspace/capabilities/capability-center-gate.tsx` (NEW),
  `frontend/src/app/workspace/capabilities/page.tsx` (EDITED),
  `config.example.yaml` (EDITED)
- Tests: `backend/tests/test_features_router.py` (flag on/off, default on)
- Delete-when: upstream ships a config switch for the Capability Center, or
  Argus stacks make its saves durable.
- 2026-10-10: `CapabilityCenterGate` renders nothing until hydration completes (`useSyncExternalStore` server snapshot false). The server never has the flag, and the page's Suspense boundary can hydrate after the sidebar already fetched it into the shared query cache, so rendering children then was a hydration mismatch (React #418; upstream's capability-center e2e after the bookmark-plugin e2e, deterministic locally, on CI for fork PR #89).
- Sync 2026-12-20: the sidebar's Capabilities entry gates through the nav registry's `isEnabled` (`capabilityCenterEnabled !== false`), see #65.

## Patch #105

**Patch #105 - IM chat-to-thread bindings stay in `channels/store.json`** (2026-10-10)

- Class: argus-edit (`ChannelService.__init__`, `backend/app/channels/service.py`).
- Intent: upstream (2026-10, migration `0038_channel_thread_bindings`) moves the bindings into a database table on every sqlite/postgres stack and renames `store.json` to `store.json.migrated` on first start, so replicas share them. Argus runs one gateway worker per stack, and host tooling reads the file: the Telegram chat-id sync, the build and minutes notifiers, Aeacus clients, the integrations probe, the threads-meta backfill and Cerberus's Telegram monitoring. `channels.binding_store` selects the store: `json` (the fork default) keeps the file, `auto` follows upstream. Unknown values are refused at start.
- Tests: `backend/tests/test_argus_channel_binding_store.py`.
- Delete-when: the acropolis host tooling reads the bindings through the table or a gateway endpoint; then set `binding_store: auto` on one stack, verify the import, and drop the patch.
- Upstream status: none (deployment-specific).
- Sync 2026-10-25: `service.py` takes upstream's runtime-config and leader-lease imports (#6988, #6843/#6746) plus `JsonChannelStore`, which implements upstream #7104's `claim_thread_id`; #126's `store.remove` tests on the JSON store are green (`test_playbook_fire.py::TestFreshThreadPerRun`). `channels/AGENTS.md`'s store bullet now says the JSON store also serves `channels.binding_store: json` (upstream's text said memory only). `channels.leader_lease.enabled: auto` resolves off on our single gateway process.

---

## Patch #106

**Patch #106 - Shadow memory pre-screen judges while maintenance review is on** (2026-10-10)

- Class: argus-edit (`MemoryJudgingCoordinator._prescreen_eligibility`, `agents/memory/signals/coordinator.py`).
- Intent: upstream's rule L8 makes a batch ineligible for the TypeSafe (Jev) pre-screen while `staleness_review_enabled` (DeerMem's default) or `consolidation_enabled` is on, because a skip would also skip that batch's maintenance review. Only `enforce` ever skips (the effective skip requires `MODE_ENFORCE`), so in `shadow` the rule only stops the measurement: with Argus's defaults shadow judged nothing. L8 now applies to `enforce` only; shadow judges, records and still extracts.
- Tests: `test_shadow_judges_with_maintenance_review_on` in `backend/tests/test_memory_prescreen.py`; the enforce case (`test_maintenance_review_disables_skipping`) is unchanged.
- Delete-when: upstream applies L8 to `enforce` only, or Argus moves the pre-screen to `enforce` with maintenance off.
- Upstream status: none sent (generic-upstreamable: the rule's own rationale names skipping).

---

## Patch #107

**Patch #107 - Extensions can add a project tab** (2026-10-10)

- Class: argus-edit (frontend: `core/extensions/contracts.ts` `SurfaceSlot`, `registry.ts` validation, `pages.ts` `pluginProjectTabs`, `components/workspace/plugin-surfaces.tsx` project context, `app/workspace/projects/[id]/page.tsx`; new `components/workspace/projects/project-plugin-tabs.tsx`).
- Intent: a plugin could add pages but nothing to the project page, whose tabs (Chats, Documents, Instructions, Settings) are hard-coded. A surface with `slot: "project-tab"` now renders as an extra tab after Settings on every project page, mounted exactly like a plugin page (same Shadow DOM mount, settings, `callBackend`, enabled state), with `context.project = {id, name, status}`. Tab values are namespaced `plugin:<namespace>:<id>`, so a plugin cannot shadow a host tab. `navigation` stays page-only. Argus uses it for the project Details tab (argus-deerflow-extension).
- Tests: `tests/unit/core/extensions/registry.test.ts` (project-tab accepted, unknown slot and project-tab navigation rejected), `pages.test.ts` (only enabled project-tab surfaces, never pages), `tests/unit/app/projects-page.dom.test.tsx` (tab after Settings, mounted with the project; host tabs only without plugins).
- Delete-when: upstream ships project-page extension slots.
- Upstream status: none sent (generic-upstreamable).

---

## Patch #108

**Patch #108 - Open a project document full screen; save an edited text document as a new version** (2026-10-10)

- Class: argus-edit (backend `app/gateway/routers/project_documents.py` new `POST /api/projects/{project_id}/documents/{document_id}/versions`; frontend `components/workspace/projects/project-documents-section.tsx` dialog, `core/projects/{api,hooks,types}.ts`, `components/workspace/code-editor.tsx` + `messages/context.ts` `useOptionalThread`, i18n keys).
- Intent: the document preview was a 720 px read-only dialog. It now toggles full screen, and a fully loaded text preview on an active project has Edit (the existing CodeEditor, which now works outside a chat) with Save and Cancel. Shelf rows are immutable and content-addressed, so Save adds a new active row with the same name (`source_kind="edit"`, `source_name` = the previous row's `source_name`, or its id when it has none) and trashes the previous row (restorable); unchanged text, or text identical to another active document, returns that row (200, `deduplicated`) and trashes nothing. Same size limit and fail-closed 404s (foreign, missing, archived) as an upload. The frontend `ProjectDocumentSourceKind` accepts `edit` and tolerates deployment kinds (e.g. Argus's `mirror`). Argus's projects mirror writes an edit of a mirrored file back to the fork.
- Tests: `backend/tests/test_project_documents_router.py::TestDocumentVersions` (new version + trash + provenance chain, mirrored `source_name` kept, unchanged and dedup no-ops, 404/400/413, archived 404); `frontend/tests/unit/components/workspace/projects/project-documents-section.dom.test.tsx` (full-screen toggle, edit and save, no edit when archived or truncated).
- Delete-when: upstream ships document versions or editing.
- Upstream status: none sent (generic-upstreamable).
- The versions route is on the personal-access-token allow list next to document upload (`app/gateway/auth/pat.py`); `test_pat_projects_policy_admits_exactly_the_mounted_routes` requires every mounted project route to be classified.

---

## Patch #109

**Patch #109 - A deployment-supplied agent store** (2026-10-11)

- Class: generic-upstreamable (backend: `config/agent_storage_config.py` `store_class`, `persistence/agents/__init__.py` selection, `persistence/agents/base.py` `AgentStoreError` + hooks `is_legacy_only` / `get_editable_soul` / `source_info` with upstream-identical defaults, `persistence/agents/file.py` `is_legacy_only`, `app/gateway/routers/agents.py`, `tools/builtins/update_agent_tool.py`; `config.example.yaml`).
- Intent: Argus keeps each stack's agent definitions in its GitHub repository (`agents/<name>/`), deployed into the legacy shared layout `{base_dir}/agents/`. The Agents API and `update_agent` refused every edit there ("only exists in the legacy shared layout") and a per-user copy would have shadowed the repository. `agent_storage.store_class: module:Class` now selects an `AgentStore` subclass (one instance per path) ahead of file/db. The two legacy-layout guards ask `store.is_legacy_only` (the file backend keeps the exact old check); responses and exports carry `store.get_editable_soul` (the authored soul, when the store composes or strips what the model sees) and, when the store reports it, `source` (omitted otherwise, so stock responses are unchanged); an `AgentStoreError(message, status_code)` from a write becomes that HTTP status with the message, and an `update_agent` error message. Duck-typed stores without the hooks keep upstream behaviour. Argus's store is `argus_deerflow_extension.agents.store:ForkAgentStore` (commits through atlas-mcp, refuses with 409 when GitHub moved).
- Tests: `backend/tests/test_agent_store_class.py` (selection and singleton, non-store class rejected, stock defaults, editable soul + source in get and export, shared-layout agent editable through the store, 409/422/502 refusals, `update_agent` reports a refusal); existing agent router, write-drain, update_agent and storage tests unchanged.
- Delete-when: upstream ships pluggable agent storage.
- Upstream status: none sent (generic-upstreamable).
- Sync 2026-10-25: the store hook is kept over upstream #6747's `FileAgentStore` check in `routers/agents.py` and `update_agent_tool.py`: our `FileAgentStore.is_legacy_only` already encodes upstream's `config.yaml` condition and SQL stores default to False, as #6747 wants; imports unioned with upstream's tool-group (#6630) and #7255 additions.
- Sync 2026-12-29: upstream resolves config and SOUL together (`load_agent_definition`) and lets an admin share an agent with a group. The router keeps upstream's flow; `get_editable_soul` and `source` apply to the user's own agents only, never to a shared one. A custom store must accept `update(..., must_exist=)`.

---

## Patch #110

**Patch #110 - Agents page: description, soul, source link, New agent** (2026-10-11)

- Class: argus-edit (frontend: `core/agents/types.ts`, `components/workspace/agents/{agent-settings-dialog,agent-card,agent-gallery,agent-create-dialog}.tsx`, i18n).
- Intent: with agent definitions stored in each stack's GitHub repository (#109), the Agents page is their editor. The settings dialog edits the description and the soul (the CodeEditor from #108, full screen), shows the store's refusal text, and links to the agent's folder on GitHub with the commit. Cards link there too. New agent is back (patch #79 had removed it because agents were only made in GitHub); it creates through the API, which commits.
- Tests: `frontend/tests/unit/components/workspace/agents/agent-github-store.dom.test.tsx` (soul shown and saved, description sent only when changed, store refusal text shown, GitHub link with short commit only when `source` is set, New agent validates the name and creates), `frontend/tests/unit/core/agents/api.test.ts` (string and validation-list `detail` become the error message for create, update and import). Tool groups are not editable yet (no frontend list of configured groups).
- 2026-10-11 follow-up: the settings dialog is 42rem wide (56rem from the `lg` breakpoint) instead of upstream's 32rem; `tests/e2e/agent-settings-layout.spec.ts` uses longer worker names so its wrapping check still bites.
- Files: `frontend/src/components/workspace/agents/agent-settings-dialog.tsx`, `frontend/src/components/workspace/agents/agent-create-dialog.tsx` (NEW), `frontend/src/components/workspace/agents/agent-card.tsx`, `frontend/src/components/workspace/agents/agent-gallery.tsx`, `frontend/src/core/agents/types.ts`, `frontend/src/app/workspace/agents/new/page.tsx` (the old wizard URL redirects to the gallery; from #79), i18n including the gallery copy `agents.description` and `agents.emptyDescription` (en + zh, from #79) (commits 8a2f0a76a, 778e6625e, 24664fbc2).
- Delete-when: upstream's agent editor covers soul and description and a store-provided source link.
- Upstream status: none sent.
- Sync 2026-10-25: `agent-settings-dialog.tsx` keeps our description and soul spreads next to upstream's `(knowledgeChanged || clearKnowledgeDefault)` knowledge spread (#6995). Upstream #6630's Tool access selector auto-merged in, which closes the "Tool groups are not editable yet" gap above; it calls `GET /api/agent-tool-groups`, which needs an nginx/Caddy location on the Argus side. `agent-github-store.dom.test.tsx`'s `@/core/agents` mock gains upstream's `useAgentToolGroups`.
- Sync 2026-10-25 (follow-up commit): patch #79 folded in. What remained of it was the `/workspace/agents/new` redirect and the gallery copy (Files above); the Agents sidebar entry it restored matches upstream's block. Upstream edits the wizard behind that URL every sync (#6628 this time), so it is a modify/delete conflict each time; its `tests/unit/app/new-agent-save.dom.test.tsx` is not carried. Tests: `frontend/tests/unit/app/new-agent-redirect.test.ts` (the redirect) and `frontend/tests/e2e/sidebar.spec.ts` ("Agents gallery header": one New Agent button, which opens the create dialog). Delete-when for the redirect: Argus adopts upstream's chat-driven wizard (its `setup_agent` also commits through `get_agent_store()`), or the old URL no longer needs to resolve.

---

## Patch #111

**Patch #111 - Deployment-supplied managed subagent store; managed thinking** (2026-10-11)

- Class: generic-upstreamable (backend: `config/agent_storage_config.py` `subagent_store_class`, `persistence/managed_subagents/__init__.py` selection, `persistence/managed_subagents/base.py` `thinking_enabled` field + `source_info` hook, `subagents/registry.py`, `app/gateway/routers/subagents.py`; frontend: Subagents settings page; `config.example.yaml`).
- Intent: Argus keeps each stack's subagents in its GitHub repository (`subagents/<name>.md`, one file per subagent) and edits them in Settings > Subagents, so the managed-subagent store must be replaceable the way #109 made the agent store replaceable: `agent_storage.subagent_store_class: module:Class` (one instance per path) wins over file/db. Managed definitions gain `thinking_enabled` (config.yaml custom agents have it since #92; Argus's `build` subagent uses it), passed to the runtime config, accepted on create/update and kept when an update omits it. The Subagents API reports where a managed definition is kept (`stored_in`, omitted when the store reports nothing) and answers a store's `AgentStoreError` (#109) with its status and message on create, update and delete. The page shows the thinking switch and an Open on GitHub link.
- Tests: `backend/tests/test_subagent_store_class.py` (selection and singleton, thinking reaches the runtime config, create/update/list carry thinking and `stored_in`, omitted thinking preserved, 409/422/502 refusals on update and delete); `frontend/tests/unit/components/workspace/settings/subagent-settings-page.dom.test.tsx` (thinking switch shown and saved only when changed, GitHub link only with `stored_in`, refusal text in the toast) and `frontend/tests/unit/core/subagents/api.test.ts` additions; existing subagent router, store and registry suites unchanged.
- Frontend files: `frontend/src/components/workspace/settings/subagent-settings-page.tsx` (thinking switch, Open on GitHub link, refusal toast), `frontend/src/core/subagents/types.ts`, i18n (commit 85b58fff8).
- Delete-when: upstream ships pluggable managed-subagent storage and managed thinking.
- Upstream status: none sent (generic-upstreamable).

---
- Sync 2026-11-21: THINNED: `thinking_enabled` on a managed definition is upstream's (#7668). The store class, `source_info` and `stored_in` stay.
- Sync 2026-12-12: `subagent_store_class` resolves only when it is a non-empty string, so a MagicMock app config (upstream #8760's lead-agent test) no longer reaches `resolve_class`.

## Patch #112

**Patch #112 - Extensions can add a tab to the Agents page** (2026-10-11)

- Class: argus-edit (frontend: `core/extensions/contracts.ts` `SurfaceSlot`, `registry.ts` validation, `pages.ts` `pluginAgentsTabs` (shares one helper with `pluginProjectTabs`), `components/workspace/agents/agent-gallery.tsx`, i18n `agents.galleryTab`; new `components/workspace/agents/agents-plugin-tabs.tsx`).
- Intent: the same as #107, for the Agents page (`/workspace/agents`). A surface with `slot: "agents-tab"` renders as an extra tab after the gallery, which becomes the first tab ("Agents"), mounted exactly like a project tab or plugin page (same Shadow DOM mount, settings, `callBackend`, enabled state) with the base surface context and no `project`. Tab values are namespaced `plugin:<namespace>:<id>`, so a plugin cannot shadow the gallery tab. With no such surface the page has no tab strip and looks as before. Import and New Agent show on the gallery tab only; a selected tab whose plugin goes away falls back to the gallery. `navigation` stays page-only. Argus uses it for a "Coding agents" tab (Claude Code, Codex, OpenCode settings) from argus-deerflow-extension.
- Tests: `tests/unit/core/extensions/registry.test.ts` (agents-tab accepted, unknown slot and agents-tab navigation rejected), `pages.test.ts` (only enabled agents-tab surfaces, never project tabs or pages), `tests/unit/app/agents-page.dom.test.tsx` (gallery tab then plugin tab, real `PluginSurfaces` mount in the Shadow DOM without a project, disposed on switching back; no tab strip without plugins; fallback when the plugin goes away).
- Delete-when: upstream ships Agents-page extension slots.
- Upstream status: none sent (generic-upstreamable).
- Sync 2026-10-25: `agent-gallery.tsx`'s header actions keep upstream #7198's `flex max-w-full flex-wrap` plus our hide-off-gallery-tab class.

---

## Patch #113

**Patch #113 - A locked channel runs as its configured owner** (2026-10-11)

- Class: argus-edit (backend: `app/channels/service.py` `channel_owner_emails_from_config`, `app/channels/manager.py` `_configured_owner_user_id` and one line in `_handle_message`; `config.example.yaml`).
- Intent: an Argus stack belongs to one person and locks its Telegram bot to their account (`allowed_users`), but without a channel connection every Telegram message ran as no web user: the threads were owned by the gateway's internal `default` user, so the owner's web UI never listed them, and files were kept under the Telegram id's bucket. `channels.<name>.owner_email` names the web user the channel's messages run as. When a message carries no owner (no connection resolved one), the manager looks the email up in the user repository and sets `owner_user_id`, so the existing owner path applies: the thread is created and run with the owner's internal auth headers, files go to the owner's bucket and `/f/` links (#102) name it. Covers every message the manager handles, including scheduled playbook fires and notify wakes. Honoured only for a channel with a non-empty `allowed_users` (otherwise ignored with a warning), because the setting lets the channel's senders act as that user. An email with no user yet is looked up again after 5 minutes (the owner may sign in to the web UI later); until then messages run unowned as before. Thread bindings stay in the channel store, so a chat keeps its thread; existing `default`-owned threads must be handed to the owner once (Argus: `scripts/atlas-telegram-owner-migrate.py`), or the owner's headers get 404 on them. A connection-bound identity (upstream channel connections) still wins. Memory follows the run user: the channel now uses the owner's web memory.
- Tests: `backend/tests/test_channel_owner_email.py` (config parsing: lock required, email normalised, non-dict entries skipped; a message without owner gets the configured owner; a connection owner is kept; an unknown email is retried after the window); existing channel manager and service suites unchanged.
- Delete-when: upstream channel connections can be pre-bound from config for a single-owner deployment (no `/connect` handshake), or upstream ships an equivalent owner setting.
- Upstream status: none sent.
- Sync 2026-10-25: the owner lookup now sits in `_dispatch_message` (upstream #6876 split it out of `_handle_message`).
- Patch #171 (2026-11-07): `channels.slack.owner_email` is also honoured for a Slack channel with `transport: relay` and no `allowed_users`: the router admits only senders it has authorized for the stack, and relayed events skip `allowed_users`. Only for slack; any other channel still needs the lock.

---

## Patch #114

**Patch #114 - Project settings: a danger zone and an honest delete** (2026-10-11)

- Class: argus-edit (frontend: `app/workspace/projects/[id]/page.tsx` `ProjectSettingsSection`, `core/projects/types.ts` `ProjectPresentation.delete_notice`, i18n `projects.dangerZone`, `archiveProjectHint`, `restoreProjectHint`, `deleteProjectHint`, `deleteProjectTypeName`).
- Intent: Archive and Delete sat directly under the name field with no separation, and the delete confirmation only describes DeerFlow's own rows. They now sit in a bordered "Danger zone" below the name, each with one line on what it does. A deployment that deletes more than DeerFlow's rows says so in the project's `presentation.delete_notice` (Argus: deleting a mirrored project also deletes its folder from the citizen's GitHub repository); the notice replaces the delete hint, is shown in the confirmation, and the Delete button stays disabled until the project's name is typed. Without a notice deletion works as before (one confirmation).
- Tests: `tests/unit/app/projects-page.dom.test.tsx` (danger zone holds archive and delete but not the name field; one-step delete without a notice; with a notice the text is shown and Delete enables only on the exact name); existing rename/archive reconciliation tests unchanged.
- Delete-when: upstream separates destructive project actions and lets a deployment extend the delete warning.
- Upstream status: none sent.

---

## Patch #115

**Patch #115 - An external scheduler behind the Scheduled tasks page** (2026-10-11)

- Class: generic-upstreamable (backend: `config/scheduler_config.py` `backend_class`, `app/gateway/deps.py` `load_scheduler_backend` and its install next to the repositories, `app/gateway/app.py` lifespan (the backend's service instead of `ScheduledTaskService`), `app/gateway/routers/features.py` `ScheduledTasksSupports`, `deerflow/scheduler/runtime.py` `scheduler_tools_enabled`; `config.example.yaml`).
- Intent: Argus schedules run in Chronos, its own scheduler, reconciled from each citizen's GitHub fork; DeerFlow's Scheduled tasks page is the interface Nicholas wants for them. `scheduler.backend_class: module:Class` is built once with the app config and must expose `task_repo`, `run_repo`, `event_repo` and `service` with the methods the Scheduled tasks router calls (the router already uses them by duck typing); they replace DeerFlow's own on `app.state`, and DeerFlow's poller is not created (a set `scheduler.enabled` is ignored with a warning). The backend's `supports` map (goals, stop_condition, limits, interval, notes, create, edit, delete) is reported under `/api/features` `scheduled_tasks.supports`, with `external: true`; both keys are omitted without a backend, so the response is unchanged for DeerFlow's own scheduler. The chat schedule tools stay off with a backend (`scheduler_tools_enabled` is false), because they drive DeerFlow's own scheduler. The frontend side is #116.
- Tests: `backend/tests/test_scheduler_backend_class.py` (no backend by default; a backend missing a part is refused; chat tools off with a backend; list, get, per-thread list, runs, events and run-now served by the backend through the real router; features report its supports, `external` and tools off); existing features, router, capability and shutdown suites unchanged (675 passed).
- Delete-when: upstream makes the scheduled-task backend pluggable.
- Upstream status: none sent (generic-upstreamable).
- Sync 2026-10-25: `routers/features.py` keeps both field sets; upstream's new `group_notifications` (#6762/#6903) is reported true only on DeerFlow's own scheduler (`backend is None`), since an external scheduler has no notification groups. The frontend side is in #116.

---

## Patch #116

**Patch #116 - The Scheduled tasks page on an external scheduler** (2026-10-11)

- Class: argus-edit (frontend: `core/features/api.ts` `ScheduledTaskSupports` / `supports` / `external`, `core/features/hooks.ts`, `core/scheduled-tasks/actions.ts` (`supports`), `components/workspace/scheduled-tasks/task-detail.tsx`, `empty-state.tsx`, `app/workspace/scheduled-tasks/page.tsx`, `components/workspace/workspace-nav-chat-list.tsx` (revises #65), `components/workspace/thread-scheduled-tasks-button.tsx` `SingleTaskMenu`, `core/threads/origin.ts`, i18n `page.descriptionExternal`, `header.active`, `header.menuLabel`).
- Intent: the frontend side of #115. With `/api/features` reporting `external` and `supports`, the page hides what the external scheduler does not offer (Edit, Duplicate, Delete, New task, the "Stops when" section) instead of showing actions that would fail, and says where schedules live. The sidebar links the page instead of the external Chronos link (#65 keeps the Chronos link without an external scheduler). A chat whose one schedule runs in it gets a header menu: an "Active" check that pauses or resumes it, Run once now and Open task (with DeerFlow's own scheduler the header link is unchanged). A Telegram thread whose topic is `sched:<id>` (Argus's per-schedule chat) carries the "Scheduled run" marker in the sidebar. A missing `supports`/`external` (DeerFlow's own scheduler, older backends) means everything, so upstream behaviour is unchanged.
- Tests: `tests/unit/core/features/api.test.ts` (supports parsing, missing keys supported), `tests/unit/core/scheduled-tasks/actions.test.ts` (unsupported actions hidden, pause and run kept), `tests/unit/core/threads/origin.test.ts` (sched topic is a scheduled run), `tests/unit/components/workspace/thread-scheduled-tasks-button.dom.test.tsx` (the header menu pauses, resumes and runs), `tests/unit/components/workspace/workspace-nav-chat-list.dom.test.tsx` (page link instead of Chronos); upstream scheduled-task suites unchanged.
- Delete-when: Argus schedules run on DeerFlow's own scheduler.
- Upstream status: not applicable.
- Sync 2026-10-25: `scheduled-tasks/task-detail.tsx` keeps upstream's notification-group section (#6762), gated `!external` (`useScheduledTasksFeature().external`), and our `supports.limits || supports.stop_condition` gate on "Stops when" (#119, #120 share the file). `task-form-dialog.dom.test.tsx` merges the two `@/core/features/hooks` mocks into one (upstream's `groupNotifications`/`isLoading` plus our `supports`/`external`/`channels`); `afterEach` resets both.
- Sync 2026-12-20: Scheduled tasks gates through the nav registry's `isEnabled` (`externalScheduler !== false`) and the Chronos link is an `external` entry in `argus-nav-items.ts`, see #65. Upstream #9063's list asks the repository for each task's latest occurrence (`list_by_user(..., include_latest_occurrence=...)`); acropolis's `ChronosTaskRepo` accepts the keyword and returns none (the sidebar run status is off, `sidebar_run_status: false`), and `test_scheduler_backend_class.py`'s fake does the same. Upstream #8620's admin `owner_user_id` reaches the same repository through list, get and pause.

---

## Patch #117

**Patch #117 - Scheduled playbook fires are marked as scheduled runs** (2026-10-11)

- Class: argus-edit (backend: `app/channels/manager.py` `_playbook_scheduled_origin` and its use in `_handle_chat_on_thread`, `_report_unattended_outcome(thread_id=)`; `app/channels/_delivery_report.py` `thread_id`; `app/gateway/routers/playbooks.py` `PlaybookFireRequest.trigger`/`timezone`).
- Intent: Chronos fires each schedule through the playbook endpoint (#43/#45), so in the web UI a scheduled chat started with the whole playbook prompt as if the user had typed it. The human message of a playbook fire now carries `deerflow_scheduled_origin` in DeerFlow's own shape (task = the schedule id, run = the Chronos run from the report URL, trigger, time zone, title, the prompt as instructions), so the chat shows upstream's "Scheduled run" card; the run is admitted with it because the channel manager is an internal caller. Chronos passes `trigger` (scheduled or manual) and the schedule's `timezone` in the fire body. The delivery report (#45) names the thread the turn ran in (`thread_id`), so the run history on the Scheduled tasks page (#115, Argus's Chronos backend) opens the right chat.
- Tests: `backend/tests/test_delivery_report.py` (thread id in the payload and passed by the manager; the scheduled-origin marker for playbook fires only, run id from the report URL, trigger and zone), `backend/tests/test_playbook_fire.py` (trigger and zone flow through; an unknown trigger is 422); `test_channels.py`'s #45 report stub takes the new argument.
- Delete-when: Argus schedules run on DeerFlow's own scheduler.
- Upstream status: not applicable (playbook fire is Argus's).
- Sync 2026-10-25: the origin marker is added after upstream's `_human_input_message_with_channel_response(..., message_id=...)` builds the human message.

---

## Patch #118

**Patch #118 - Project files in a repository, and a clearer project page** (2026-10-11)

- Class: argus-edit (frontend: new `core/projects/files.ts` (`filesSourceOf`, `repoFileOf`, `orderedTabs`), `core/projects/types.ts` (`ProjectPresentation.tabs`, `files`, `instructions_url`), `app/workspace/projects/[id]/page.tsx` (ordered tabs, the first shown; Files label; instructions scope line and source link), `components/workspace/projects/project-documents-section.tsx` (Files header, repository links, Trash and Edit limited to the writable folder, Edit on GitHub, no Attach), i18n `projects.files*`, `instructionsScope`, `instructionsSource`, `openRepository`, `viewOnRepository`, `editOnRepository`, reworded `agents.settingsSoulHint`).
- Intent: Nicholas found the project page confusing: the same STATE.md in Documents and in a read-only Details tab, documents without a link to where they live, and Soul vs Instructions unclear. Argus mirrors each project folder from the citizen's GitHub fork (projects/<slug>/), and the shelf rows carry their repository path in `source_name`. A project's `presentation` now describes that: `tabs` orders the tabs (the first is shown on open; Argus puts its Overview tab first), and `files` (folder, file and edit URL templates with `{path}`, the writable folder, editable suffixes) turns Documents into Files: a header links the folder, each mirrored row links its file, rows outside the writable folder offer Edit on GitHub instead of Trash and in-app editing, Markdown inside the writable folder stays editable, and Attach to chat is not offered (every project chat can already read the files; attach copied a snapshot into one chat). `instructions_url` links where the instructions are kept. The Instructions tab says what instructions are for (this project's chats only) as opposed to an agent's soul, and the Agents page's soul hint says the reverse. Without these keys the page is as before.
- Tests: `tests/unit/core/projects/files.test.ts` (https-only links, suffix filter, writable/editable, URL encoding, `..` refused, tab order), `tests/unit/components/workspace/projects/project-documents-section.dom.test.tsx` (Files header and repository link, no Attach, Trash only in the writable folder, Edit on GitHub, in-app edit only for writable Markdown, an ordinary project unchanged), `tests/unit/app/projects-page.dom.test.tsx` (presentation tab order, first tab shown, Files label, instructions scope and link).
- Delete-when: upstream lets a deployment back project documents with a repository.
- Upstream status: none sent.

---

## Patch #119

**Patch #119 - The scheduled-task form on an external scheduler** (2026-10-11)

- Class: argus-edit (backend: `app/gateway/routers/features.py` `ScheduledTasksSupports.once`, `context`; frontend: `core/features/api.ts`, `components/workspace/scheduled-task-schedule-input.tsx` (`types`), `components/workspace/scheduled-tasks/task-form-dialog.tsx`).
- Intent: with #115/#116 the Scheduled tasks page lists Chronos schedules; this lets the page create and edit them too. The form asks only for what the scheduler offers: the goal, the safety cap (runs and end time), the chat choice (`supports.context`) and one-time or interval schedules (`supports.once`, `supports.interval`) are hidden when not offered, and the schedule-type toggle disappears when only recurring schedules exist. With an external scheduler a schedule's name is fixed once (Argus: its file name), so the title is read-only when editing. Without `supports` everything is shown as before.
- Tests: `tests/unit/components/workspace/scheduled-tasks/task-form-dialog.dom.test.tsx` (fields hidden for an external scheduler, title fixed on edit, everything shown otherwise; the features hook is mocked), `tests/unit/core/features/api.test.ts` and `backend/tests/test_scheduler_backend_class.py` (the two new keys).
- Delete-when: Argus schedules run on DeerFlow's own scheduler.
- Upstream status: not applicable.
- Sync 2026-12-29: the form keeps `types` and `supports.limits` around upstream's new time previews and unavailable-timezone notice.

---

## Patch #120

**Patch #120 - Scheduled runs in a web chat** (2026-10-11)

- Class: argus-edit (backend: `app/gateway/routers/playbooks.py` `PlaybookFireRequest.thread_id`/`fresh`/`owner_email`, `_fire_into_web_chat`, `_retry_while_busy`; `app/gateway/services.py` `launch_scheduled_thread_run(context=)`; `app/gateway/scheduled_task_validation.py` `context_modes_for`, `channel:<name>` modes; `app/gateway/routers/scheduled_tasks.py` passes the backend's modes; `app/gateway/routers/features.py` `channels`; frontend: `core/scheduled-tasks/types.ts` and `api.ts` (`channel:${string}`), `core/features/api.ts` and `hooks.ts` (`channels`), `components/workspace/scheduled-tasks/shared.tsx` `channelOfContext`, `task-form-dialog.tsx` (a button per channel), `task-detail.tsx` (the Does line), i18n `form.contextChannel`, `detail.contextChannel`).
- Intent: Argus schedules (Chronos, through the playbook endpoint #43) delivered only to Telegram. Nicholas wants a schedule made on the web to run in a web chat by default, with Telegram as the alternative. The fire body now takes `thread_id` (run in that chat, which must exist and belong to the owner) or `fresh` (a new chat each run, titled with the schedule name and local time), plus `owner_email`, the schedule's owner, resolved to the web user. The run is server-started through upstream's `launch_scheduled_thread_run` (schedule origin, the "Scheduled run" card), with the schedule's memory mode and allowed tools in the run context and `argus_schedule_id`/`argus_report_url` in the run metadata so the scheduler backend can report the outcome when the run completes. A busy chat is retried every 30 s for about 20 minutes, then reported failed. An external scheduler can name channels (`backend.channels`); each becomes a context mode `channel:<name>` ("Run in its Telegram chat") next to a new chat each run and an existing chat, and a channel task stores no thread id. Without `thread_id`/`fresh` the fire goes to the IM channel as before, and without backend channels the modes are upstream's two.
- Tests: `backend/tests/test_playbook_web_chat.py` (fresh chat as the owner with context, metadata and origin; an existing chat only when it is the owner's; owner required and known; busy retried then reported failed; channel modes accepted only when the backend names them, and they clear the thread), `backend/tests/test_scheduler_backend_class.py` (features name the channels), `tests/unit/components/workspace/scheduled-tasks/task-form-dialog.dom.test.tsx` (the channel button, fresh stays the default, no chat id sent), `tests/unit/components/workspace/scheduled-tasks/task-detail.dom.test.tsx` (the Does line names the channel).
- Delete-when: Argus schedules run on DeerFlow's own scheduler.
- Upstream status: not applicable.
- Sync 2026-11-28: `launch_scheduled_thread_run` takes upstream #8598's `subagent_enabled` beside our `context`; the run context is built as `run_context` (upstream's local named `context` shadowed the parameter), launcher context first and the server-owned `non_interactive`, `user_id` and `subagent_enabled` after it.

---
- Sync 2026-12-12: on update, clearing `thread_id` for fresh-chat and `channel:` modes follows upstream #8870's guard (only when `context_mode` or `thread_id` is in the edit); create and every mode change still clear it, so a channel task still stores no thread id.

## Patch #121

**Patch #121 - Ariadne: production-safe Langfuse tracing** (2026-10-11)

- Class: argus-edit (backend: new `packages/harness/deerflow/tracing/argus.py` (masking, `should_export_span`, the untraced-thread set and its preload, `display_user`, stack and channel tags); `tracing/factory.py` `build_tracing_callbacks` fails open, `_create_langfuse_handler` passes `mask`, `should_export_span`, `flush_at=64`, `flush_interval=2`, `environment` and bounds `OTEL_BSP_MAX_QUEUE_SIZE` (512); `tracing/metadata.py` user = email (`deerflow_user_id` keeps the id), tags `stack:`, `channel:`; `runtime/runs/worker.py` reads the chat's switch on every run; `app/gateway/app.py` lifespan preloads switched-off chats (fails closed on error); `app/gateway/routers/threads.py` PATCH applies the switch at once and does not count it as activity; `app/channels/commands.py`, `telegram.py`, `manager.py` `/notrace [on|off]` (`_toggle_tracing`), `packages/harness/deerflow/skills/slash.py`, `contracts/slash_skill_contract.json` and frontend `core/skills/slash.ts` reserve `notrace`; `packages/harness/pyproject.toml` `langfuse>=4.7`, `uv.lock` 4.15.6).
- Intent: Argus runs a shared self-hosted Langfuse ("Ariadne", one organization per citizen, 7-day retention) so each citizen can inspect their own chats. Upstream's integration raised on a missing key or a failed handler, which fails every run on the stack (the class of the 2026-08-02 outage); it now logs once and runs untraced. Traces name the person (the signed-in user's email, else the stack owner from `ATLAS_STACK_OWNER_EMAIL`/`PYTHIA_CALLER_EMAIL`), the stack (`ARGUS_PROJECT`) and the channel (`deerflow_origin`: web, telegram, schedule, ...; subagents `channel:subagent`). A chat whose metadata says `ariadne_tracing: "off"` exports nothing: since langfuse 4.7 every span carries `session.id` (= thread id), so one `should_export_span` check covers the lead agent, subagents, the memory updater and title calls. The set is loaded at start-up, refreshed by every run, the PATCH route and `/notrace`; if the start-up load fails, only chats a run has checked are exported. A bare model call as the root (the memory updater) carries the chat only as `langfuse.observation.metadata.langfuse_session_id`, which the filter checks too. The mask replaces base64 images with a size note (view_image re-sends every image each turn), redacts credentials (the Cerberus patterns plus Argus seat tokens, sandbox keys and job passes), caps one string at 128 KB, a prompt at 1 MB and graph state at 256 KB (keeping the system prompt and the latest messages), and drops a field rather than ship it unmasked on a bug. SDK 4.15.6: v4 servers accept 4.0-4.6 with up to ~15 min ingestion delay, and 4.5.1 ignored the flush kwargs unless the env vars were set.
- Tests: `backend/tests/test_argus_ariadne_tracing.py` (masking, export filter, fail-closed preload, preload from SQLite, attribution, tags, `/notrace`, switch is not activity); `test_tracing_factory.py` (fail-open replaces the two raise tests; client kwargs), `test_tracing_metadata.py`, `test_worker_langfuse_metadata.py`, `test_client_langfuse_metadata.py`, `test_subagent_executor.py` (user is the email), `test_slash_skills.py` (`notrace` reserved).
- Sync 2026-10-12 (canary finding): on a real Atlas run only the ROOT span carries `session.id`; graph steps, model and title calls under it carry none, so the export filter alone let a switched-off chat's children through. The worker now reads the switch BEFORE assembly, and the lead agent and the subagent executor attach no tracing callbacks to a switched-off chat (`is_thread_untraced`). The export filter stays for bare model roots (memory updater, goal check), which carry the chat as observation metadata. Test: `test_worker_langfuse_metadata.py::test_run_agent_attaches_no_tracing_to_a_switched_off_chat`.
- Sync 2026-10-12 (toolbar): the chat toolbar shows an extension's conversation-action group as its icon alone (`size="icon"`, like Export and the other header buttons), with the label as tooltip and accessible name; the sidebar menu keeps icon and label. `extensionIcon` gains `spool` (Ariadne's thread) (`frontend/src/components/workspace/conversation-extension-actions.tsx`, `frontend/src/core/extensions/registry.ts`, plugin docs en/zh). Test: `frontend/tests/unit/core/extensions/actions.dom.test.tsx` (toolbar group renders its icon without a visible label).
- Sync 2026-10-12 (one click): a conversation-action group may name one of its actions as `toolbarAction`; the chat toolbar button then runs it on click (no menu; the action's label is the tooltip) while the sidebar menu keeps the full list. Ariadne uses it so the spool icon opens the chat's traces directly (`frontend/src/core/extensions/contracts.ts`, `actions.ts`, `components/workspace/conversation-extension-actions.tsx`, plugin docs en/zh). Tests: `frontend/tests/unit/core/extensions/actions.dom.test.tsx` (direct run, fallback to the menu, non-string contained).
- Sync 2026-10-12 (failed tools): a tool span is ERROR when DeerFlow treats its result as an error. Langfuse's callback marks a tool span ERROR only when the ToolMessage it is handed already says `status="error"`, but DeerFlow sets that later, in `tool_result_meta.normalize_tool_message` (a non-zero bash exit code, an "Error:" prefix, a JSON error, a failed subagent), so a bash call that exited 128 reached Ariadne as a success and an error filter missed every Atlas-side failure (thread 7e27cdcc). `tracing/argus.py` `tool_error_message` runs the same classification on a copy, and `callback_handler` wraps the SDK handler so `on_tool_end` records `level=ERROR` with a short (300 characters), masked status message: the SDK otherwise copies the raw output into the status message, which no mask function sees. The override mirrors langfuse 4.15.6 `CallbackHandler.on_tool_end` (`_log_debug_event`, `_detach_observation`, `_clear_root_run_resume_key`, `_reset`) and falls back to the SDK's own method when those are missing. `tracing/factory.py` builds the handler through it. Tests: `test_argus_ariadne_tracing.py` (short masked message, only DeerFlow errors, the original message untouched, and a real langfuse 4.15.6 client with an in-memory exporter exporting the failed call as ERROR and the clean one not).
- Delete-when: upstream ships masking, export filtering and per-thread opt-out in its Langfuse integration, or Argus stops tracing.
- Upstream status: the fail-open part is generic-upstreamable.
- Sync 2026-10-25: langfuse 4.15.6 sets the `httpx` logger to WARNING when `langfuse.logger` is imported, so upstream's WeCom URL-redaction tests (`test_channel_file_attachments.py::TestWecomMediaUrlGate`) failed whenever a tracing test ran earlier in the same shard; they now pin `httpx` to INFO themselves. In a gateway the same import keeps httpx request lines at WARNING, which is what #44's dropped pin did.
- Sync 2026-11-21: upstream #8433 deleted `test_tracing_metadata.py`; the deletion is accepted, `test_argus_ariadne_tracing.py` covers the patch.
- Sync 2026-12-12: the Ariadne handler subclasses upstream #8886's sanitizing Langfuse class (`make_sanitizing_callback_class`); the sanitizer overrides `on_chat_model_start`, ours `on_tool_end`. The spool icon moves to `ARGUS_EXTENSION_ICONS` in `registry.ts` (upstream #8759 exports `EXTENSION_ICONS`, which a test holds equal to the backend list).

## Patch #122

**Patch #122 - Project-scoped new chats on the agent chat page** (2026-10-12)

- Class: argus-edit (frontend: new `components/workspace/chats/use-project-new-chat.ts` (the `?project=` read, the `POST /api/threads` pre-create with `project_id`, the submission fence) and `components/workspace/projects/project-affiliation-badge.tsx`, both moved out of `chat-page.tsx`; `app/workspace/agents/[agent_name]/chats/[thread_id]/page.tsx` uses them: first submit awaits the pre-create, `onPrepareThread`, `projectId` for the composer, the project chip; `chat-page.tsx` uses the same hook and shows the chip for a new project chat too).
- Intent: the project page's "New chat" links to `/workspace/chats/new?project={id}`, and Argus routes every new chat to the citizen's Atlas agent page (`/workspace/agents/atlas/chats/new`, an nginx redirect in acropolis). The agent page had no project handling, so the chat started unfiled: no project instructions or documents, no Argus project context, not listed under the project. Now the first message creates the chat already filed under the project, exactly as on the plain chat page, and the chip shows the project from the empty chat on.
- Tests: `frontend/tests/unit/components/workspace/chats/use-project-new-chat.dom.test.tsx` (pre-create via `ensureProjectThread`, existing chats ignore the param, an unavailable project refuses the send with a toast, the fence moves on a conversation switch and on a project-scope change; the stale-drop itself is upstream's page code since 2026-10-25).
- Delete-when: upstream's agent chat page handles `?project=` (then drop the agent-page half and keep only what upstream lacks).
- Upstream status: generic-upstreamable (upstream's agent chat page has the same gap).
- Sync 2026-10-25: re-expressed onto upstream #7249 (model controls before submit). `use-project-new-chat.ts` returns `{ projectParam, ensureProjectThread, submissionEpochRef }`; `prepareSubmission` is gone. The fence is the same `useRef` epoch with the same deps (`threadId`, `projectParam`) as upstream's inline one, so `chat-page.tsx`'s `handleSubmit` is upstream's verbatim: model choice (`prepareModelControl`, which can wait on the picker card), epoch check, project pre-create (`ensureProjectThread`), epoch check, then upstream's conversation-default `createThread` (skipped when `projectParam` is set, upstream's own condition); the only carry there is `submissionEpochRef` in the deps. The agent chat page keeps upstream's own fence (`[agent_name, threadId, user?.id]`) with `projectParam` added, awaits `ensureProjectThread()` plus an epoch check after the model-choice check, and its conversation-default `createThread` gets `&& !projectParam`. Upstream's welcome-layout effect (`setIsWelcomeMode(isNewThread)`) is back on the agent page (#162's commit had dropped it there without a reason).

## Patch #123

**Patch #123 - Title generation off the critical path** (2026-10-12)

- Class: config-expressed (`title.timeout_seconds` default None and `title.background` default false keep upstream behaviour byte-identical; atlas-template sets 5 s and true).
- Intent: `TitleMiddleware.aafter_model` awaits a second model call inside the first model step. On atlas-nicholas (Ariadne review, 2026-10-12) it added 1.6-4.7 s to every new thread, and one stalled title stream (TTFT 0.4 s, then nothing) held a turn for 71 s, because only the model's own `request_timeout: 600` applied. `timeout_seconds` bounds the call and falls back to the local title. `background` starts the call as a task after the first model step and returns `{"title": ...}` at the first later model step that finds it done, or in `aafter_agent` before the run ends (bounded by the same cap). Pending tasks are keyed by thread id.
- Files: `config/title_config.py`, `agents/middlewares/title_middleware.py`.
- Tests: `backend/tests/test_title_background.py` (upstream default waits, timeout fallback, title at a later step, collected at run end, bounded end wait, threads kept apart, local title without a model, no-op end).
- Delete-when: upstream bounds or backgrounds title generation.
- Upstream status: generic-upstreamable.

## Patch #124

**Patch #124 - Sandbox prewarm** (2026-10-12)

- Class: config-expressed (`sandbox.prewarm` default false keeps lazy acquisition).
- Intent: the sandbox is released at the end of every run and reclaimed on the next run's first sandbox tool (warm-pool reclaim: health check, docker inspect through the socket proxy, ownership round trip, new client), which cost 3.5-5 s after the first model call of most working turns. With prewarm, `SandboxMiddleware.abefore_agent` (lazy branch) starts the same `reuse_or_acquire_async` under the run's lease owner as a background task, only for a thread whose checkpoint names a sandbox. The first tool waits on the lease manager's per-thread serializer and reuses the binding; the task records `sandbox_id` in the run context, so the worker's run-end fence releases it whether or not a tool ran. `release_sandbox_execution_lease_async` drains a still-running prewarm (60 s cap) before releasing, so a late binding cannot outlive the run.
- Files: `config/sandbox_config.py`, `sandbox/middleware.py`, `sandbox/lease.py`.
- Tests: `backend/tests/test_sandbox_prewarm.py` (binds and is released at run end, drained when still in flight, off by config, not for a thread without a sandbox, a failed prewarm leaves the lazy path).
- Delete-when: upstream acquires a known thread sandbox eagerly without blocking `before_agent`.
- Upstream status: generic-upstreamable.
- Sync 2026-10-25: RETIRED by decision d1 (Nicholas, 2026-10-25): upstream #6998 (16d36ccd2, with #7045) ships its own `sandbox.prewarm` under the same config key and context-key constant name but with different behaviour; the auto-merge had defined `prewarm` and `SANDBOX_PREWARM_CONTEXT_KEY` twice, so ours silently won and both mechanisms would have run. `sandbox/lease.py` is upstream's file verbatim (our `SANDBOX_PREWARM_CONTEXT_KEY = "_sandbox_prewarm_task"`, `_PREWARM_DRAIN_SECONDS` and `_drain_prewarm` are gone; upstream's `__deerflow_sandbox_prewarm` key, cleanup marker and `close_sandbox_prewarm_context` remain), `sandbox/middleware.py` loses `_maybe_prewarm` (upstream's `abefore_model` -> `start_sandbox_prewarm` and `aafter_agent` -> `close_sandbox_prewarm` are the only hooks; #101 is the only carry left there), `config/sandbox_config.py` has only upstream's `prewarm` next to `prewarm_max_concurrent` (default 1), and `backend/tests/test_sandbox_prewarm.py` is upstream's (add/add conflict). Fleet behaviour with `sandbox.prewarm: true` and `AioSandboxProvider`: upstream's speculative prewarm is on for async gateway runs (web, IM, Chronos) and async subagents; it fires once per run from `abefore_model`, only when the thread state has NO sandbox and the latest human message has a code fence, a path, a command line or a traceback (URLs stripped first; upload turns qualify); it never reclaims an existing thread sandbox, so a working thread again pays the 3.5-5 s reclaim on its first sandbox tool (the pre-#124 behaviour); it ignores `allowed_tools`; `prewarm_max_concurrent` (1 per provider instance per process) holds a permit until the prewarm is claimed or the run ends, and foreground acquisition never waits on it.

## Patch #125

**Patch #125 - Durable context: the changing parts at the tail** (2026-10-12)

- Class: config-expressed (`prompt_cache.durable_context_volatile_at_tail` default false keeps one block after the system prompt).
- Intent: `DurableContextMiddleware` renders goal, summary, delegation ledger, active skills, tool-artifact handles and task notes in one hidden data message right after the system prompt, on every model call. The ledger, skills and artifact handles change on most steps of a run, and every change made SGLang's radix cache recompute everything after that point: the whole conversation, 40-75k tokens and 4-5 s TTFT per affected call, 7 of 14 calls in one atlas-nicholas turn (Ariadne, 2026-10-12, cut at token 32,512). With the switch, goal and summary (which change only on `/goal` or compaction) stay at the head; the changing parts go in a second data message at the end of the request, before a trailing user message so the user's request stays last. Same provenance and `durable_context_data` marker on both messages.
- Files: `config/prompt_cache_config.py` (new `prompt_cache` section), `config/app_config.py`, `agents/middlewares/durable_context_middleware.py`, `agents/lead_agent/agent.py`.
- Tests: `backend/tests/test_durable_context_volatile_tail.py` (default unchanged, head/tail split, user request stays last, the prefix before the newest messages is identical across steps, no tail message when nothing changes).
- Delete-when: upstream keeps run-volatile context out of the prompt prefix.
- Upstream status: generic-upstreamable (upstream's prompt caching targets provider breakpoints; a self-hosted radix cache needs a stable prefix).
- Sync 2026-12-12: durable-context half RETIRED (its Delete-when met): upstream #7334 renders the head once into `durable_context_snapshot` and appends later changes as persisted `<durable_context_update>` messages after the latest turn, so every request extends the previous one for every model. `durable_context_volatile_at_tail` is still read but moves nothing in this middleware; it still places #155's receipt ledger. `test_durable_context_volatile_tail.py` is deleted, `_data_message` and `_insert_at_tail` with it.

## Patch #126

**Patch #126 - Fresh thread per run for a schedule's own IM topic** (2026-10-12)

- Class: argus-edit (`PlaybookFireRequest.history`, `keep` default).
- Intent: `thread: own` reconciles to the synthetic topic `sched:<id>`, and the channel manager reuses that topic's thread on every fire, so an hourly playbook re-read its own earlier runs until summarization at 96k tokens. meeting-prep on atlas-nicholas re-prefilled 73-94k tokens cold every hour (TTFT 7-8.5 s, 12 times a day) to answer ".". With `history: none` the endpoint drops the topic's binding before publishing, and the manager creates a new thread in the same chat. Only `sched:` topics: a real IM topic a person talks in is never reset. Telegram threads live under the chat's own user bucket, so no web sidebar fills up.
- Files: `app/gateway/routers/playbooks.py`.
- Tests: `backend/tests/test_playbook_fire.py::TestFreshThreadPerRun` (drops the binding, keep is the default, real topics and the main chat untouched, unknown value 422).
- Delete-when: the external scheduler can ask for a fresh IM thread natively.
- Upstream status: argus-specific (the playbook fire endpoint is argus).

## Patch #127

**Patch #127 - Finish on deadline** (2026-10-13)

- Class: config-expressed (`run_limits.finalize_on_stop` default false keeps the upstream hard stop).
- Intent: at `wall_clock_seconds` (or `max_model_calls`) the hard stop strips every tool call on the model message that crossed the limit. On atlas-ashish (Ariadne trace 605cfd06, 2026-10-12) that message carried three `atlas_create_schedule` calls for the daily refresh the citizen had asked for; they never ran, so the app was committed but never refreshed. With the switch, a message whose tool calls are ALL in `run_limits.finalize_tools` (default: atlas_commit_app, atlas_commit_project, atlas_create_schedule, atlas_update_schedule, present_files) runs once; the next model call gets a short "the finishing calls ran, now answer" note; a tool-free answer then ends the run as written (stop_reason still stamped, no #98 synthesis call), and any further tool call is stopped as before. One grace step per run, a mixed batch is stripped. A run whose model can call a finalize tool also gets warning wording that says to commit and schedule what works now, and a second reminder `final_warning_seconds_before_stop` (default 120) before the stop.
- Files: `config/run_limits_config.py`, `agents/middlewares/run_deadline_middleware.py`, `config.example.yaml`.
- Tests: `backend/tests/test_run_deadline_finalize.py` (off by default, one batch then stop, answer after grace has no stub, mixed batch stripped, grace on the model-call cap, grace note injected, build wording and second warning, chat runs keep the upstream wording).
- Delete-when: upstream lets pending side-effect calls complete at a run deadline.
- Upstream status: generic-upstreamable (the allowlist is config).

## Patch #128

**Patch #128 - A failed Telegram run is reported as failed** (2026-10-13)

- Class: argus-edit (bug fix, no switch).
- Intent: the Telegram branch of `ChannelManager._handle_streaming_chat` tracks stage emojis and `values`, then `continue`s before the `error` frame check the other channels use. A run that ended in an `error` frame therefore looked like an empty answer: a scheduled fire was reported to Chronos as `silent` (closed `ok`) and the citizen heard nothing; an interactive turn showed "(No response from agent)". atlas-ashish 2026-10-13 07:27 CEST, run dc87e6ad: the Surfly dashboard refresh hit GraphRecursionError after 58 model calls, nothing was committed or sent, Chronos run 42623 recorded ok. The Telegram branch now records the error frame. An unattended fire with no answer text sends one line naming the schedule and the cause ("reached the run's step limit" for GraphRecursionError) and reports `failed` with `<name>: <message>`, which Chronos already closes as `error` (`scheduler/src/routes/api.py::report_run_output`). Partial answer text is still delivered as before and reported `failed`. Error frames on every channel now keep their name (`RunErrorFrame`; `str()` keeps upstream's text so the thread-busy check is unchanged).
- Files: `app/channels/manager.py`.
- Tests: `backend/tests/test_channel_unattended_run_error.py` (failed fire notifies and reports failed, a clean empty fire stays silent, interactive Telegram error shows the error text, partial text kept and reported failed); `test_channel_stream_errors.py` unchanged and green.
- Delete-when: upstream's Telegram streaming path consumes error frames. For the run-continues part (below): the manager re-attaches to a continuing run (`runs.join`) and delivers its answer, or upstream stops running channel turns past a dropped request.
- Upstream status: generic-upstreamable for the error-frame half; the notice is argus (playbook fires).
- Sync 2026-10-25: re-expressed onto upstream #7104 (085924a3d, run admission and inbound idempotency): `RunErrorFrame` subclasses upstream's `_RunFailedFrame`, so admission treats an error frame as terminal (the dedupe key is released) and our name and message survive for the notice and the Chronos report. New, following upstream #6876 (`on_disconnect: continue` for IM runs): a request that broke after the Gateway admitted the run is not reported as failed. Streaming path: `keep_dedupe_key = _keep_dedupe_key_after(...)` is decided once; `run_continues` (key kept, not an "already admitted" 409) replaces the generic error and `_unattended_failure_text` with `_run_continues_text` (`RUN_CONTINUES_MESSAGE` when interactive, a schedule-named line when unattended), appended to any partial text, and sends no Chronos report (Chronos's timeout fallback records the fire as unreported). `runs.wait` path: a `ReadTimeout`, `ReadError` or `RemoteProtocolError` gets the same notice and keeps the key instead of "An internal error occurred". Upstream's `ALREADY_ADMITTED_MESSAGE` is reworded to "This message is already being processed. Its answer will appear in this conversation." (one carried line in an upstream constant; product-neutral, so it can go upstream with coalesce, #149 and #150). Tests: `test_channels.py::TestChannelManager::test_broken_stream_reports_failed_only_before_admission` (new); `test_unattended_stream_reports_outcome_once` now fails through an error frame (a transport break after the first frame is a continuing run).
- Sync 2026-11-21: failure paths use upstream #8383's `_send_error_then_release_dedupe` (reply, then release the key) and report the outcome after; the new step-limit branch (#7588) reports a scheduled fire as failed and keeps the schedule-naming text.
- Sync 2026-12-12: the channel run tests patch `thread_runs.start_run_reporting_reuse` (upstream #8843 routes `stream_run` and `wait_run` through it), with upstream's `support.run_start.reporting_reuse` helper.

## Patch #129

**Patch #129 - "Command too long" says the limit and what to do** (2026-10-13)

- Class: argus-edit (message only, no switch).
- Intent: `SandboxAuditMiddleware` rejected an over-long bash command with "Command blocked: command too long. Please use a safer alternative approach." atlas-ashish trace 605cfd06 (2026-10-12) spent 82 s generating a 6,203-token heredoc, got that message, and had to infer the fix. The block now names the command length and the configured `sandbox.command_max_chars`, says nothing ran, and points at write_file plus a short bash command. Other block reasons keep upstream's wording.
- Files: `agents/middlewares/sandbox_audit_middleware.py`.
- Tests: `backend/tests/test_sandbox_audit_middleware.py::TestCommandTooLongMessage`.
- Delete-when: upstream's rejection message carries the limit and an alternative.
- Upstream status: generic-upstreamable.

## Patch #130

**Patch #130 - Skill auto-routing: ignore framework hints, delegate skills on @name only** (2026-10-13)

- Class: (a) argus-edit bug fix, no switch; (b) config-expressed (`skills.mention_only_skills` default empty keeps upstream bare-word routing).
- Intent: (a) `is_real_user_message` counted the HumanMessages middleware appends to a request (`progress_hint`, `deadline_warning`, `budget_warning`, `loop_warning`, `forced_stop_synthesis`, `auto_skill_activation`) as the user's request. `SkillAutoRoutingMiddleware` picks the last real user message, so on the call that carried a progress or efficiency hint it routed the hint, found no skill and dropped the `<auto_skill_activation>` block; the next call put it back. Two prefix-cache misses each time (atlas-ashish dashboard refresh a77ecc08, calls 24 and 50, 2026-10-13: 105k tokens re-read). The names are now excluded centrally; the other caller (slash-skill activation) wants the same. (b) A single distinctive skill name in the text auto-routes that skill. For the delegate skills that hand work to another agent that also matched ordinary prose: atlas-ashish typed "signing claude" (meaning clause) and got the full /claude skill injected, and the answer mentioned Claude Code. Skills listed in `skills.mention_only_skills` route only on an explicit `@name` (an e-mail address does not count); slash commands are unchanged (SkillActivationMiddleware).
- Files: `utils/messages.py`, `config/skills_config.py`, `agents/middlewares/skill_auto_routing_middleware.py`, `config.example.yaml`.
- Tests: `backend/tests/test_skill_auto_routing_middleware.py` (bare word ignored, @mention routes, e-mail ignored, unlisted skills unchanged, hint names are not user messages, the block stays on the user request when a hint is appended).
- Delete-when: upstream excludes injected hints from user-intent detection and offers mention-only routing.
- Upstream status: (a) generic-upstreamable; (b) generic-upstreamable as a config list.
- Sync 2026-12-20: (a) folds into upstream #9327, whose `SYNTHETIC_HINT_MESSAGE_NAMES` (`utils/messages.py`) `is_real_user_message` already skips; the fork adds `deadline_warning`, `forced_stop_synthesis` and `auto_skill_activation` to that set (marked `[argus patch #130]`; all three are request-only `request.override` messages) and drops its own `FRAMEWORK_HUMAN_MESSAGE_NAMES` and the extra check. (b) is unchanged.

## Patch #131

**Patch #131 - Bind a playbook run's allowed tools** (2026-10-13)

- Class: config-expressed (`tool_search.bind_schedule_allowlist` default false keeps deferral).
- Intent: under `tool_policy.source: agent` a schedule's `allowed-tools` list is the run's whole tool set (#43), typically 8-15 tools, yet its MCP tools were still deferred. A playbook that used one of them (bq_query in every atlas-ashish fde-trial-status fire and the dashboard refresh, 2026-10-12/13) first called it, got "deferred and has not been promoted yet", called tool_search, and then, because the chat template renders tools before the system prompt, re-read the whole 84-88k-token thread (7.5-8.3 s per fire). With the switch the allowlist names join the always-bind patterns for that run, so the tool list is fixed from the first call. Interactive runs are unchanged.
- Files: `config/tool_search_config.py`, `agents/lead_agent/agent.py` (`deferral_exclude`), `config.example.yaml`.
- Tests: `backend/tests/test_schedule_allowlist_binding.py` (off by default, allowlist added, no schedule no change, allowlisted MCP tool bound and others deferred, whole allowlist bound).
- Delete-when: upstream stops deferring tools a run's own allowlist already narrows to.
- Upstream status: argus-specific (schedule allowlists are #43).

## Patch #132

**Patch #132 - Prewarm the sandbox for a playbook fire on a new thread** (2026-10-13)

- Class: config-expressed (`sandbox.prewarm_playbook_runs` default false keeps lazy acquisition on new threads).
- Intent: #124 prewarms only a thread whose checkpoint already names a sandbox. Playbook fires with `history: none` (#126) start a new thread every time, so each fire still paid the 3.4-3.7 s acquire on its first file or shell call (atlas-ashish fde-trial-status, dashboard refresh, morning briefing, 2026-10-12/13). With the switch, an unattended run whose `allowed_tools` (#43) names a sandbox tool (bash, read_file, write_file, ls, glob, grep, str_replace) starts the same lease-manager `acquire_async` the first tool would make, in the background under the run's lease owner; the tool then finds that owner's binding under the per-thread serializer. Release is #124's: the run-end fence drains and releases it whether or not a tool ran. Interactive new threads and playbooks without sandbox tools stay lazy; a thread that already has a sandbox still follows `sandbox.prewarm`.
- Files: `config/sandbox_config.py`, `sandbox/middleware.py`.
- Tests: `backend/tests/test_sandbox_prewarm_playbook.py` (prewarm then the tool reuses the binding and run end releases it, off by default, no sandbox tools stays lazy, interactive stays lazy, existing thread still keyed on `prewarm`).
- Delete-when: as #124.
- Upstream status: argus-specific (playbook allowlists are #43).
- Sync 2026-10-25: RETIRED with #124 by decision d1. `_SANDBOX_TOOL_NAMES` and `_playbook_run_uses_sandbox` left `sandbox/middleware.py`, the `prewarm_playbook_runs` field left `config/sandbox_config.py`, and `backend/tests/test_sandbox_prewarm_playbook.py` is deleted. All 21 atlas configs still set `prewarm_playbook_runs`; `SandboxConfig` is `extra="allow"`, so it loads as an ignored extra (verified with the atlas template's sandbox section; a two-line `[argus]` comment in `sandbox_config.py` says so). Follow-up (fork PR, after the image is promoted): remove the key and the #124/#132 comments from atlas-template `config.yaml.template`. Upstream's prewarm does not look at the run's allowlist, so a path-looking prompt on a schedule without sandbox tools can start a sandbox (released at run end).

## Patch #133

**Patch #133 - Present produced outputs instead of failing the run** (2026-10-13)

- Class: config-expressed (`artifact_delivery.auto_present` default false keeps upstream's fail-closed delivery check).
- Intent: the run worker fails a run with "Artifact delivery incomplete: no produced output artifact was presented" when it created or changed files under `/mnt/user-data/outputs` and called `present_files` on none of them. On atlas-ashish (thread 0cf0bd0e, 2026-10-12 21:45 CEST) the fifth version of a runbook was written but not presented; the turn showed as an error and the citizen had to ask "link?". With the switch, before the verdict the worker adds the produced paths to the thread's `artifacts` channel (the same reducer update `present_files` makes, via `aupdate_state` with no `as_node`, so the graph has no pending step) and records the delivery as `stage: auto_presented`, `satisfied: true`, `auto_presented_paths`. More than `artifact_delivery.max_paths` (default 20) files, a failed state update, or an agent without `aupdate_state` keep the old error.
- Files: `config/artifact_delivery_config.py` (new), `config/app_config.py`, `runtime/runs/worker.py`.
- Tests: `backend/tests/test_run_worker_auto_present.py` (real checkpointed graph: artifacts merged and no pending step; off by default; too many outputs; a failed update keeps the error; worker-level run succeeds with an auto_presented delivery event). `test_run_worker_delivery.py` unchanged and green.
- Delete-when: upstream presents produced outputs itself or relaxes the check.
- Upstream status: generic-upstreamable as an option.
- Sync 2026-11-21: the auto-present call is re-inserted in the success path of `runtime/runs/worker.py`; the merge had dropped it. Upstream #8410 requires delivery only for goal runs, so the call no longer hangs on a delivery error: it runs whenever a run left produced outputs unpresented, and an ordinary run still shows its files.

## Patch #134

**Patch #134 - Subagents follow the #125 durable-context layout** (2026-10-13)

- Class: config-expressed (rides `prompt_cache.durable_context_volatile_at_tail`, default false).
- Intent: #125 wired the switch into the lead agent's `DurableContextMiddleware` only. The subagent chain (`build_subagent_runtime_middlewares`) built its own without it, so deep-research and other subagents still rendered the changing artifact handles right after the system prompt (atlas-nicholas canary 2026-10-12 21:41 CEST: subagent calls re-read their whole history as handles accumulated). The subagent chain now passes the same flag.
- Files: `agents/middlewares/tool_error_handling_middleware.py`.
- Tests: `backend/tests/test_durable_context_volatile_tail.py` (subagent chain follows the switch, default unchanged).
- Delete-when: as #125.
- Upstream status: part of #125.

## Patch #135

**Patch #135 - DeerMem memory-update runaway guards** (2026-10-13)

- Class: config-expressed (every new key defaults to None = today's behaviour).
- Intent: DeerMem's memory-update call had no completion cap, the client's default timeout and retries, and a failed update left the watermark in place, so the same batch (plus every newer turn) was fed again on the next update. atlas-ashish 2026-10-12 21:51 CEST: one update reasoned for 1,540 s, emitted 131,072 completion tokens, failed with "No valid memory update JSON object found" and was lost; the serial queue held the next update about 25 minutes. Fleet, 7 days to 2026-10-13 (LiteLLM SpendLogs, glm-5.3-flash, prompts over 20k on atlas keys, n=1,158): completion p50 2.5k, p90 40k, p95 49k, largest normal 83,782; 13 calls at the 131,072 ceiling and one at 587,460 tokens over 14,281 s; normal updates took up to 2,064 s on a slow provider. `memory.backend_config.model` gains `max_tokens`, `request_timeout_seconds` and `max_retries` (passed to `init_chat_model` as `max_tokens`, `timeout`, `max_retries`); a response cut at the cap (`finish_reason` length / max_tokens) logs a warning. `memory.backend_config.max_failed_batch_attempts`: after N consecutive failed calls for one thread the batch is skipped (watermark advanced, warning logged); a success resets the count. The counter is a bounded LRU like the watermarks.
- Files: `agents/memory/backends/deermem/deermem/config.py`, `deermem/core/llm.py`, `deermem/core/updater.py`.
- Tests: `backend/tests/test_deermem_runaway_guard.py` (caps passed to the client, none by default, default keeps re-feeding, skip after N failures then only new turns flow, a success resets the count).
- Delete-when: upstream DeerMem bounds its extraction call and gives up on a poisoned batch.
- Upstream status: generic-upstreamable.
- Sync 2026-10-25: verified against upstream #7205 (persisted DeerMem watermark). `config.py` keeps `max_failed_batch_attempts` under upstream's new header comment; `updater.py` (auto-merged) advances a skipped batch through `_watermark_set`, which now writes through to upstream's `.metadata/watermarks.json` sidecar, so a skip survives a restart. New test `test_deermem_runaway_guard.py::test_a_skipped_batch_stays_skipped_after_a_restart` (FileMemoryStorage, a fresh updater: the poisoned batch is not fed again, only new turns).

## Patch #141

**Patch #141 - Cross-tab preferences sync cannot ping-pong** (2026-10-13)

- Class: argus-edit (frontend; no overlay exists for the frontend).
- Intent: every tab caches the account's preferences under `deerflow.preferences.<user>` and refetched `GET /api/v1/auth/preferences` on every `storage` event for that key, then rewrote the key when its own serialization differed. Two tabs whose bundles parse the same reply differently never agree: a tab loaded before upstream added the `locale` preference (#6393, reached the fleet in the 2026-10-10 sync) stores four fields, a newer tab five, so each write made the other tab refetch and rewrite at network speed. atlas-ashish served 406k such GETs and atlas-salome 290k between 10:00 and 16:00 CEST on 2026-10-12 (about 33 per second from one browser), salome again from 07:39 CEST on 2026-10-13 with four tabs open; 41% of the user journal in that window, which pushed older gateway logs out. A storage event now refetches only when the stored value disagrees with this tab on a field both know (a missing field counts as unknown, not as a difference), and storage-driven refetches are throttled to one per 2 s with a trailing refetch. Focus, online, start and edits still read the server as before.
- Files: `frontend/src/core/settings/user-preferences.ts`.
- Tests: `frontend/tests/unit/core/settings/user-preferences-crosstab.dom.test.tsx` (an older sibling tab that rewrites the same reply in four fields: 1 request instead of an unbounded loop; a genuinely different value from another tab still refetches; a burst of 20 storage events costs at most 2 requests). `user-preferences.dom.test.tsx` now watches `safeLocalStorage.setItem`: jsdom's Storage proxy bypasses `Storage.prototype`, so the old spy could not see any write.
- Delete-when: upstream compares cross-tab preference writes semantically or stops refetching on storage events.
- Upstream status: generic-upstreamable (any release that adds a preference field triggers it for users with long-lived tabs).

## Patch #142

**Patch #142 - Open-mode replacement does not touch a netproxy it never had** (2026-10-13)

- Class: argus-edit (harness; `LocalContainerBackend.destroy`).
- Intent: `destroy` removed the restricted-mode sidecar `deer-flow-netproxy-<digest>` and its networks whenever `requires_replacement` was set, even in an open-mode process replacing a sandbox that was itself provisioned open (an uncertain-shell-outcome quarantine, a shell-capacity mismatch). Such a sandbox never had a sidecar. On Argus the gateway reaches the engine through a per-stack socket proxy that admits only the stack's own `argus-<stack>-sandbox-*` names, so the fixed, unprefixed sidecar name is refused (403), the stop raises before the main container is stopped, and startup reconciliation retries every minute: atlas-aphiwe from 2026-10-11 22:11 CEST and atlas-vamsi 2026-10-13 18:25-20:58 CEST, about 60 refusals an hour, a stuck 3 GB sandbox each, and Cerberus `sockproxy_policy_probe` findings until a gateway restart. The cleanup now runs for an open-mode replacement only when the sandbox's own labels (`_persisted_sandbox_mode`) say it was provisioned under a restricted mode. Restricted-mode processes are unchanged, and a sandbox that is absent or cannot be inspected keeps the upstream cleanup.
- Files: `backend/packages/harness/deerflow/community/aio_sandbox/local_backend.py`.
- Tests: `backend/tests/test_aio_sandbox_local_backend.py` (`test_open_mode_replacement_destroy_touches_sidecar_only_for_restricted_sandbox`: an open-labelled sandbox is stopped with no sidecar or network cleanup; absent and unreadable sandboxes keep the cleanup. The upstream `test_open_mode_replacement_destroy_removes_restricted_sidecar_and_networks` now states that its sandbox was labelled `allowlist`).
- Delete-when: upstream records the provisioned mode on `SandboxInfo`, or treats a refused sidecar teardown as absent for open-provisioned sandboxes.
- Upstream status: generic-upstreamable (any deployment that scopes engine access by sandbox name hits it).

## Patch #147

**Patch #147 - Durable-context layout per model; the contract from call 1** (2026-10-19)

- Class: config-expressed (`prompt_cache.volatile_tail_models` default `["local-qwen"]`, read only while `prompt_cache.durable_context_volatile_at_tail` is true; `prompt_cache.durable_context_contract_always` default `None` = follows that switch). With the #125 switch at its default false nothing changes for any model.
- Intent: #125 put the changing durable-context parts in a tail message for every model on a stack. SGLang's radix cache reuses any shared prefix, so local-qwen improved (calls that extend the previous request 76% to 83%). OpenAI, and Anthropic under LiteLLM's last-message breakpoint, reuse a prefix only where an earlier request ended; with the tail removed and re-added every call, request N+1 is never an extension of request N. Ariadne, 2026-10-13 to 10-19, calls over 8k whose previous call in the run used the same model: gpt-5.6-sol extends 57% to 7%, claude-opus-5.5 37% to 11% (Opus cache-write tokens 1.64M on 10-13, 19.54M on 10-14); about $85-105 of avoidable spend in six days on five stacks (marko, sasha, vipin, salome, ashish). Separately, the authority-contract SystemMessage was built only once the first data existed, so `SystemMessageCoalescingMiddleware` grew the system message mid-run and that call missed every cache (trace b296af7f call 03: 0 cached, divergence at character 44,536 of 60,703). Now the lead chain (`build_middlewares`) and the subagent chain (`build_subagent_runtime_middlewares`) resolve the layout for their own model via `durable_context_layout(app_config, model_name)`: fnmatch patterns against the model's config `name` and its `model` id; `["*"]` restores #125's stack-wide reading, `[]` turns the tail off, and a chain built without a model keeps #125's reading. With `contract_always`, `DurableContextMiddleware._inject` emits the contract on every call even when there is no data. Existing boolean configs parse unchanged.
- Migration: after the pin carrying #147 is promoted, the five stacks that set `durable_context_volatile_at_tail: false` as a stopgap (marko, sasha, salome merged; ashish, vipin held) drop that override; the atlas-template `true` then gives local-qwen the tail and every cloud model the head layout, both with a stable contract. No template change is needed for the default model list.
- Files: `config/prompt_cache_config.py`, `agents/middlewares/durable_context_middleware.py`, `agents/lead_agent/agent.py`, `agents/middlewares/tool_error_handling_middleware.py`.
- Tests: `backend/tests/test_prompt_cache_per_model.py` (defaults unchanged, only matched models on the tail, name or model id match, `*` and `[]`, no model keeps #125, contract follows the switch, old booleans parse, layout from the app config, stub config is upstream, contract present before any data, empty state untouched without it, system head unchanged when the first data appears, head layout extends the previous request, tail layout cannot, subagent and lead chains use their own model, default config upstream). `test_durable_context_volatile_tail.py` unchanged and green.
- Delete-when: as #125, or upstream offers per-provider cache layouts.
- Upstream status: generic-upstreamable together with #125.
- Sync 2026-12-12: layout half RETIRED with #125's durable-context half (upstream #7334). Kept: `contract_always`, now one more condition on the contract, so a tool-free request carries it from call 1 (upstream #9171 adds it whenever tools are bound). `test_prompt_cache_per_model.py` tests the request through `_prepare_request`; the tail-layout test is deleted.

## Patch #148

**Patch #148 - DeerMem stores plain text, so escaping cannot accumulate** (2026-10-19)

- Class: generic-upstreamable (bug fix, no switch; upstream main `fee0cd0c` of 2026-10-19 has the same code).
- Intent: the memory-update prompt HTML-escapes every memory string (`_escape_memory_for_prompt`, upstream #4044, `quote=True`), the model rewrites summaries and facts from that text, and `_apply_updates` stored its output verbatim. Nothing unescaped it, so each cycle added a level: `'` became `&#x27;`, then `&amp;#x27;`, and injection escaped once more (atlas-nicholas Ariadne trace 82419b0f, 2026-10-19: the model read `&amp;amp;#x27;Augmented Web Proxy&amp;amp;#x27;`). Escaped summaries on 8 stacks, double-escaped on atlas-nicholas and atlas-ashish (marko 769 entities in three sections). `_normalize_memory_update_data` now undoes exactly the one level of escaping the prompt added, in every string it will store: `user`/`history` section summaries, new-fact `content`, `category` and `sourceError`, and consolidation `content`/`category`. Only the entities `html.escape` emits are undone (`&lt; &gt; &quot; &#x27; &#39;`, then `&amp;`), once, so a literal entity in a real memory survives ("Prefers &amp; over 'and'", "Use &lt;br&gt; in Telegram HTML"; a repeat-until-clean updater turned them into "&" and "<br>") and other entities a person wrote stay. Levels that accumulated before this patch do not grow any more and are cleaned by the repair script, the only place that repeats the round until the text stops changing. Injection safety is unchanged: rendering escapes again (`prompt.py` `_escape_summary`, `_format_fact_line`, and the update prompt itself). `_fact_content_key` compares unescaped text, so a plain new fact still duplicates its escaped stored copy before the repair runs.
- Repair: `backend/scripts/argus_repair_deermem_escaping.py`, one-off, ships in the image. Dry run by default; `--apply` copies each changed user's tree to `{storage_path}/backups/deermem-unescape-<UTC>/` (or `--backup-dir`) and writes through DeerMem's storage API (cross-process file lock, `expected_revision`, one re-read on conflict, retrieval-index notifications). A scope that fails for any reason is recorded on its own JSON line and the run continues with the next one (exit 1 when any failed). Refuses to run on a build without this patch. Memory lives at `{storage_path}/users/{user_id}/memory.json` (summaries) and `{storage_path}/users/{user_id}/agents/{agent}/facts/{xx}/{fact_id}.md` (facts), with the derived index in `{storage_path}/.retrieval`; on Argus `storage_path` is the gateway's DEER_FLOW_HOME (host `projects/<stack>/data`).
- Files: `agents/memory/backends/deermem/deermem/core/updater.py`, `backend/scripts/argus_repair_deermem_escaping.py` (new).
- Tests: `backend/tests/test_deermem_unescape_idempotent.py` (one round undoes exactly one level; plain text and foreign entities kept; "Prefers &amp; over 'and'" and "Use &lt;br&gt; in Telegram HTML" survive the prompt round trip and two full update cycles as summary and fact; parsed summaries, facts and consolidations are plain; two full update cycles leave a summary unchanged; an already escaped summary does not grow; the next prompt shows exactly one level and still neutralises `</current_memory>`; a plain new fact duplicates its escaped stored copy). `backend/tests/test_argus_repair_deermem_escaping.py` (dry run writes nothing; apply backs up the pre-repair bytes, repairs summaries and facts to a fixed point, keeps every other field, a second run changes nothing; one failing scope is recorded and the others still run; user filter; missing root).
- Delete-when: upstream DeerMem unescapes model output before storing, or stops escaping the update prompt's memory JSON.
- Upstream status: generic-upstreamable (every DeerMem deployment accumulates it).
- Sync 2026-10-25: compatible with upstream #6971/#7442 (DeerMem confidence parsing: out-of-range fact confidence dropped, unusable consolidation confidence defaulted, finite `extend_by`), which is numeric only; this patch unescapes content, category, sourceError and summaries, and both apply side by side. `test_deermem_unescape_idempotent.py` and `test_memory_update_normalization.py` green.

## Patch #149

**Patch #149 - Channel threads record their agent for the web route** (2026-10-19)

- Class: argus-edit (bug fix, no switch; the lead-agent default is unchanged: no key is written when runs use `lead_agent`).
- Intent: `_get_or_create_thread` called `_create_thread(client, msg)` without an agent, and `_create_thread` writes `agent_name` only for an explicit `/agent use`. Every Telegram or scheduled thread therefore carried only `channel_source`; the frontend's `pathOfThread` sent it to `/workspace/chats/<id>`, whose runs carry no agent, and the worker built the default agent without the citizen's SOUL or the Atlas base prompt. atlas-quinten thread 311ba158 (outreach-sync, 2026-10-15/16): 16 web runs as `__default__`, invented facts in cold mails and an app edit where a question was asked; 435 of 435 channel threads created fleet-wide that week had no `agent_name`. `_create_thread` and the re-registration in `_ensure_thread_registered` now record `agent_name` from `_web_agent_name`, which resolves the agent exactly as the run does (`_resolve_run_params`: message override such as a playbook's runner, thread pin, session `context.agent_name`, session `assistant_id`) and never raises. It is not written as `channel_agent_name`, so it is not a pin: a later change to the channel's session agent still applies to the thread's channel runs.
- Backfill: `backend/scripts/argus_backfill_channel_thread_agent.py`, one-off, ships in the image, run inside each gateway (the stack's own database role). Dry run by default; `--apply` saves each affected row's metadata to `$DEER_FLOW_HOME/backups/threads-meta-agent-backfill-<UTC>.json`, then adds `agent_name` to `threads_meta` rows that have `channel_source` and no agent, in one transaction with a row lock and a re-check, keeping `updated_at` (sidebar order). The agent is the one each thread's latest run used (its `context.agent_name` or `config.configurable.agent_name` in the `runs` table, the value the worker also stamps on the run's checkpoints), so a pythia-ext or pythia-internal channel thread is not relabelled Atlas; a thread with no run or a run on the default agent is left alone and listed under `undetermined`. A `/agent use` pin gets its own agent; a `lead_agent` pin is left alone. `--agent X` limits the write to threads whose agent is X.
- Files: `app/channels/manager.py`, `backend/scripts/argus_backfill_channel_thread_agent.py` (new).
- Tests: `backend/tests/test_channel_thread_agent_metadata.py` (session agent recorded and not pinned, playbook runner recorded, `assistant_id` session normalized, lead-agent threads unchanged, `/agent use` keeps its pin, re-registered thread records it, an invalid session agent never blocks creation). `backend/tests/test_argus_backfill_channel_thread_agent.py` (row selection; the run's agent from either carrier; dry run counts and writes nothing and reports undetermined threads; apply backs up, records each thread's own agent (atlas, coder, pythia-internal), leaves undetermined ones alone, keeps `updated_at`, second run is a no-op; `--agent` limits the write; provider filter; refuses `lead_agent`; opt-in Postgres run of the JSON update under `TEST_POSTGRES_URI`).
- Delete-when: upstream records the effective agent on channel-created threads.
- Upstream status: generic-upstreamable (any channel with a session-level custom agent hits it).
- Sync 2026-10-25: kept in upstream #7104's `_create_gateway_thread` (the `elif` branch writing `THREAD_AGENT_METADATA_KEY` from `_web_agent_name`), which `_create_first_thread` and `/new` both use. Deliberately not passed as `agent_name=`: that writes `channel_agent_name`, a pin. Upstream #7445 validates only the thread-create `assistant_id` field and the manager sends none, so there is no 422 path. `test_channel_thread_agent_metadata.py` green.

## Patch #150

**Patch #150 - A deleted bound thread heals once instead of failing every message** (2026-10-19)

- Class: argus-edit (bug fix, no switch).
- Intent: `_ensure_thread_registered` (#90) verifies a channel binding once per process and remembers it in `_registered_threads`; afterwards the binding is trusted (early return). A thread deleted after that check (atlas-ion deleted his Telegram DM thread 1fb78dd1 from the web sidebar, between 2026-10-15 07:52 and 10-16 09:22 CEST) made every later run fail with `POST .../runs/stream 404 NotFoundError: Thread 1fb78dd1 not found`, logged only, and the person got "An error occurred while processing your request. Please try again." 7 times on 10-16 and 10-19 until the binding was healed by hand. Now `forget_thread` drops every per-process fact about the thread (`_registered_threads`, `_channel_metadata_synced`, the agent and model pins, with a model-cache generation bump), and `_heal_missing_thread` registers the thread again under the same id (or, if that fails for another reason, heals as the first check does and binds a fresh thread), then the run is retried once on the healed id, resolved again (`_resolve_run_again`: the first attempt carried this process's cached `/agent use` and `/model` pins for the deleted thread, which must not apply to the new conversation; what the caller added after resolving, such as channel policy, is kept). The gateway answers a thread owned by someone else with the same "Thread X not found" (authz hides existence) and refuses to re-create that id with a 404; that case is not healed, nobody is told the conversation was deleted, the binding stays trusted and the original error stands. Three entry points: the streaming path (`_stream_healing_missing_thread` wraps `client.runs.stream`; the 404 arrives before the first event, so nothing was published for the failed attempt, and `thread_ref` carries a changed id into the delivery), the `runs.wait` path, and `_load_thread_agent` when the agent pin was not cached yet. Only `NotFoundError` whose message names this thread (`Thread <id> not found`) heals; other 404s and a second failure keep the generic reply. An interactive message gets `MISSING_THREAD_NOTICE` as a separate progress message; an unattended fire heals silently. `DELETE /api/threads/{id}` calls `forget_thread` on the channel manager (best-effort), so the next message re-checks the binding.
- Files: `app/channels/manager.py`, `app/gateway/routers/threads.py`.
- Tests: `backend/tests/test_channel_missing_thread_heal.py` (only this thread's 404 matches; streaming run on a deleted thread heals, retries, re-records the agent (#149) and tells the person with no generic error; retries only once; a refused re-registration retries on the fresh thread and delivers there; another 404 is not healed; an unattended fire heals without a notice; the `runs.wait` path heals; another owner's thread is not healed and gets no notice on either path; the retry does not carry the deleted thread's `/agent use` pin on either path; a 404 while loading the agent pin heals before the run; `forget_thread` drops every cache; the DELETE route evicts the caches and still succeeds without a channel service).
- Delete-when: upstream re-verifies a channel binding when a run reports its thread missing.
- Upstream status: generic-upstreamable.
- Sync 2026-10-25: kept on upstream #7104's structure: `_stream_healing_missing_thread` wraps the stream (with a per-frame `_note_run_confirmed`), and the `runs.wait` heal sits after upstream's admitted-conflict, busy and stale-pin branches, followed by upstream's `_note_run_confirmed` and reused-run handling. Rebinding stays by overwrite (`_create_thread` -> `_store_thread_id`, never upstream's insert-if-absent claim). The retry keeps the SAME Idempotency-Key and keyed human message id (the headers and input of `stream_kwargs`/`run_kwargs` are reused; only config and context are resolved again); verified that upstream refuses a missing thread before admission (`require_permission(owner_check, require_existing)` 404s before the handler, and `start_run` re-checks before `create_or_reject` records the key), so the keyed retry is admitted. A successful heal on the same id, and #90's fallback to a fresh thread in `_ensure_thread_registered`, now call upstream #7357's `on_thread_replaced(old)` (`_notify_channel_thread_replaced`). Tests (`test_channel_missing_thread_heal.py`): `test_the_retry_keeps_the_messages_idempotency_key_and_message_id` (stream and wait, same id and fresh thread), `test_a_healed_thread_tells_the_adapter_the_old_one_was_replaced`, `test_the_gateway_refuses_a_missing_thread_before_admission_so_the_keyed_retry_is_admitted` (real `start_run` and `RunManager`).


## Patch #151

**Patch #151 - A closing note does not replace the content it closes** (2026-10-20)

- Class: argus-edit (`app/channels/_final_reply.py` new, two hook lines in `app/channels/manager.py`).
- Intent: channel delivery sends the text of the run's last AI message. atlas-dima's morning brief told the model to append the day's topic keys to a log "after delivering"; the model wrote the brief in the AI message that also carried the `write_file` call, then ended on a closing note, so Telegram got only "Brief above; log updated." (2026-10-13, Chronos 42764), "Brief is delivered above, nothing further pending." (10-14, 43020) and "Brief delivered and topic log updated." (10-20, 46257). 2 of 5 briefs that week, with real action items, and Chronos recorded all of them as delivered. For an unattended run (both the `runs.wait` and the streaming path; the streaming path only without a stream error), when the final text is a closing note and an earlier AI message of the same turn carries substantive text, the delivery is that text followed by the note. Closing note: at most 160 characters on at most two lines, and it refers to a delivery that already happened (`above`, `delivered`, `sent`, `posted`). Substantive: at least 200 characters and three times the note. The turn ends at the last human message that is not hidden from the UI, as for `_extract_response_text`. A final text that is already trivial (filler or a #34 silence announcement such as "No updates. Staying silent, prep already sent.") is never recovered, so a poll that narrated next to a tool call and then went quiet stays silent. Interactive runs (the web chat shows every message) and clarifications are unchanged. Measured on the fleet's runs of the 30 days to 2026-10-20 (every run whose final lead-agent text was at most 300 characters while an earlier one had at least 200): 3 channel runs match and all 3 are Dima's lost briefs; the 2 other channel runs of that shape (atlas-ashish FDE trial reports, narration then the real report) are left alone by both the wording and the length rules.
- Files: `app/channels/_final_reply.py` (new), `app/channels/manager.py`.
- Tests: `backend/tests/test_channel_closing_note_delivery.py` (the three Dima runs' messages with verbatim AI texts are recovered; the two atlas-ashish runs are not; short real answers, a 160+ character note, a three-line note, no substantive earlier text, a previous turn's text, a clarification are left alone; hidden control messages and list content blocks; three silent poll endings after 260 characters of narration stay silent on both paths; end to end through the streaming Telegram path with Chronos reporting the delivered text, the interactive path unchanged, and the `runs.wait` path).
- Delete-when: upstream delivers the run's substantive output rather than its last AI message, or playbook prompts never end on a note (citizen fix DIM-F1 removes Dima's trigger, not the class).
- Upstream status: argus-specific (unattended channel delivery is #30/#45).
- Sync 2026-10-25: also applied to upstream #7104's reused-run result (`_admitted_turn`), so a redelivered message that joins an admitted run gets the same recovery.
- Sync 2026-12-29: the closing-note recovery runs on upstream #9602's choice of final text, then upstream's attachment rules, then #152.

## Patch #152

**Patch #152 - Raw tool-call markup is never delivered as a reply** (2026-10-20)

- Class: argus-edit (`app/channels/_final_reply.py`, hooks in `app/channels/manager.py`).
- Intent: when a model's tool call is not parsed, it can end the run with the call's text as its answer. atlas-vipin's hourly meeting-prep poll called `function=calendar_list_events` (not a valid tool) and then answered `<tool_call>\n<|im_start|>function_calendar_list_events>\n<parameter=days>...`; delivery sent it to Telegram at 23:51 CEST on Saturday 2026-10-17 and Chronos recorded the run as delivered (run 11f2d321, Chronos 45146; the same on 2026-09-29, Chronos 36546). The final reply of every channel run (both the `runs.wait` and the streaming paths, the streaming path only without a stream error) now has tool-call markup removed: an opener at the start of a line (`<tool_call>`, `<function=name>` and the observed `<functionfunction=name>`, `<function_calls>` / `<invoke name=`, `<|im_start|>`, Kimi's `<|tool_calls_section_begin|>` / `<|tool_call_begin|>`) through its closer and any closers right after it, or to the end, but only when it is a call: the opener names one itself (`<function=name>`, `<invoke name=`) or what follows it is empty or call-shaped (a `<parameter` or `<invoke` tag, a Qwen function tag, Kimi's argument token, a JSON object with a name and arguments). Prose about the format ("<tool_call> wraps a JSON object"), a chat-template explanation, fenced and 4-space-indented code blocks and mentions inside a line are untouched. On unattended runs a reply that is only a JSON tool-call object (`{"name", "arguments"}`, the `function` wrapper, `tool_calls`) counts as markup too; interactive chats keep it, since someone may have asked for that JSON. Then: an unattended reply whose remainder is trivial on its own (blank, filler or a #34 silence announcement) and with no presented files is not sent and the run is reported to Chronos as `failed` ("final reply was raw tool-call markup ..."); any other remainder goes out without the markup. An interactive reply is changed only when nothing but markup is left (it then becomes a one-line notice); otherwise the chat gets it exactly as written. Replayed over all 11,648 lead-agent final texts of the fleet's last 60 days: 3 hits (the two atlas-vipin deliveries and an atlas-quinten web reply that was a whole unparsed `write_file` call), no false positives (atlas-vamsi's answers about the `<tool_call>` format are untouched).
- Files: `app/channels/_final_reply.py`, `app/channels/manager.py`.
- Tests: `backend/tests/test_channel_tool_call_markup.py` (the verbatim atlas-vipin, atlas-nicholas `function=` and atlas-quinten replies strip to nothing; Claude, plain Qwen, chat-template and Kimi forms; text around markup kept; prose mentions, fenced and indented examples, prose after an opener, a chat-template line, a brief and other JSON untouched; an unclosed opener dropped only before call-shaped content; JSON tool-call blobs only on unattended runs; the unattended and interactive decision tables; end to end: the Saturday-night poll sends nothing and reports failed, a brief with trailing markup is sent without it, an interactive chat gets the notice, the `runs.wait` path refuses too).
- Delete-when: upstream refuses or strips unparsed tool-call text in the final answer (or the model runtime stops emitting it).
- Upstream status: generic-upstreamable (any IM channel delivery).
- Sync 2026-10-25: also applied to upstream #7104's reused-run result (`_admitted_turn`).

## Patch #153

**Patch #153 - A shell result is graded by its exit code, not by words in its output** (2026-10-20)

- Class: argus-edit (harness; `tool_result_meta.normalize_tool_message`).
- Intent: for a `bash` result with a non-zero exit marker (`Exit Code: N`, `Command exited with code N`, `exit=N`), `normalize_tool_message` ran the shared keyword rules over the whole output. The output is whatever the command printed, so any "500", "401", "unexpected error", "not installed" or "rate limit" in it graded the bash tool itself: `internal`, `auth` and `config` are `recoverable_by_model: false` with `stop`, and ToolProgressMiddleware blocks the tool for the rest of the run on the first one. atlas-marko 2026-10-20 06:28 CEST (run bca67986, seq 114): a node script exited 1 and echoed its own minified source, which contains `mrr>500?'Medium'`; bash was blocked at seq 115 and the model retried it 22 times (80 LLM calls instead of 22 to 39, 4.45M tokens). A non-zero exit is now graded by the code alone: 126 (not executable) `permission`, 127 (command not found) `not_found`, every other code the new `command_failed` category (`recoverable_by_model: true`, `try_alternative`), so repeated failures stay WARNED with a command hint ("Read its error output and change the command") and never block bash. A timeout (124, the sandbox's hard timeout and `timeout(1)`) is `command_failed` too: as `transient` it was not model-recoverable, so four failed commands and then a silent `timeout 30 cmd` blocked bash. Only the trailing exit marker counts (as `sandbox.tools._BASH_EXIT_MARKER_TAIL_RE`): an earlier `exit=0` or `Exit Code: 0` line in the output no longer grades a failed command as a success. This is the one exit-code table and `COMMAND_FAILED_ERROR_TYPE` is defined only here. `command_failed` joins `TOOL_RESULT_ERROR_TYPES`, so progress events record it instead of `unknown`. Results without an exit marker are unchanged: a clean exit stays a success whatever it prints, and the tool's own `Error:` replies (a sandbox that would not start, an exception) keep the keyword rules. Other tools are unchanged. This fixes the shared classifier for every consumer (#143 re-graded bash the same way behind a switch until it was dropped on 2026-10-25).
- Files: `agents/middlewares/tool_result_meta.py`, `agents/middlewares/tool_progress_middleware.py` (the `command_failed` hint).
- Tests: `backend/tests/test_tool_result_meta_shell_exit.py` (the exact seq 114 output is `command_failed`, not internal, and the next bash call runs; keywords in failed-command output never grade it; 126/127 keep their meaning and 124 is `command_failed`; four failures and a silent timeout do not block bash; only the trailing marker counts; `bash_tool`; a clean exit printing "500" is a success; a tool-level `Error:` keeps the keyword rules; `web_fetch` still grades HTTP 500 as internal; repeated failures get the command hint). `test_tool_result_meta.py`, `test_tool_progress_middleware.py`, `test_sandbox_audit_middleware.py` unchanged and green.
- Delete-when (since 2026-10-25): upstream's bash-exit grading takes precedence over the `Error:`-prefix and JSON-error branches and maps 126/127 (send as a follow-up PR to #7271).
- Upstream status: generic-upstreamable (any coding run whose failing output prints a status-like number hits it).
- Sync 2026-10-25: THINNED onto upstream #7271 (2f0cd407f): one exit parser, upstream's `deerflow.utils.bash_exit.bash_exit_status` (before the merge both parsers coexisted and upstream's `failed_bash` branch was unreachable behind ours). Removed: `_SHELL_EXIT_CODE_RE` and the `exit=N` marker form (no producer emits it); a trailing `Command exited with code N` after other output is no longer a marker (upstream accepts it only as the whole body, the only shape providers emit). Kept as our delta: upstream's `failed_bash` branch moved FIRST (before the tool-status, `Error:`-prefix and JSON-error branches) and graded by `_shell_exit_meta(marker)`: 126 permission, 127 not_found, else `command_failed` (`COMMAND_FAILED_ERROR_TYPE`, which ToolProgressMiddleware's hint table imports) with its progress hint. Source is upstream's `content_analysis` (was `tool_return`; no consumer distinguishes). The `exit_code` meta key (from #73) was kept at the merge only for #143's `regrade_tool_meta`; it went with #143 in the decision d6 follow-up (`_make_meta` is upstream's again, `ToolResultMeta.exit_code` removed, no other reader). Pre-stamped meta now gets upstream's legacy-checkpoint repair (a `content_analysis` success on a failed bash is re-graded) and still `_sync_message_status` (#73). Tests: upstream's `test_bash_nonzero_exit_marker_is_a_recoverable_error` and `..._does_not_classify_arbitrary_stdout_as_an_auth_error` reconciled to `command_failed`; ours: the `exit=9`/`exit=3` cases replaced by producer shapes, and a tail `Command exited with code 2` is pinned as output (`test_tool_result_meta.py`, `test_tool_result_meta_shell_exit.py`).
- Follow-up 2026-10-25 (decision d6, #143 dropped): tests no longer assert an `exit_code` key (`test_only_the_trailing_exit_marker_counts` checks the grade and status instead; #73's `test_shell_nonzero_exit_is_public_error_with_exit_code` became `test_shell_nonzero_exit_is_public_error`).
- Sync 2026-11-21: RETIRED. Upstream #7986 and #8396 grade a shell result by its exit status ahead of any text and removed classification by words. The `command_failed` type and the 126/127 mapping are gone; `test_tool_result_meta_shell_exit.py` is deleted.

## Patch #154

**Patch #154 - A removed sandbox reads as absent behind the socket proxy** (2026-10-20)

- Class: argus-edit (harness; `LocalContainerBackend._inspect_container_entries` and `_is_container_running`).
- Intent: `docker inspect <name>` without `--type` falls back through the other object types when no container has that name, and its swarm probes ask the engine for `GET /info`. The per-stack socket proxy (acropolis `services/acro-sockproxy`) refuses that route, so the CLI prints `Error response from daemon: sockproxy: GET /info is not on the allowlist` next to `error: no such object: <name>`. `_inspect_container_entries` is deliberately all-or-nothing on stderr and read the extra line as an inspect failure, so `is_absent` / `inspect_runtime` raised instead of reporting the container gone, and `_retire_absent_quarantine` could never retire the sandbox: atlas-aphiwe thread a7ea1a15 failed every file and shell tool from 2026-10-12 15:39 CEST ("Unexpected error initializing sandbox: RuntimeError: Failed to inspect containers with docker: ...", 9 failures in the week to 2026-10-20, the checkpoint still naming sandbox `fddadb70f132161c`). Fresh threads were unaffected; only a thread whose container had been removed was bricked. That exact denial line (version-stripped path, so always `GET /info`) is now dropped before the strict checks. In `_inspect_container_entries` it is excused only when every queried name is reported missing; with any name present, any other proxy refusal, or any other unrecognized line, the batch still fails. `_is_container_running` applies the same drop before its full-message missing-container match, so discovery stops logging "Could not verify container" for a removed sandbox.
- Files: `backend/packages/harness/deerflow/community/aio_sandbox/local_backend.py`.
- Tests: `backend/tests/test_aio_sandbox_sockproxy_info_probe.py` (the exact atlas-aphiwe stderr makes `is_absent` true, `inspect_runtime` None, `_is_container_running` false, discovery silent and strict `_batch_inspect` empty; one denial per missing name in a batch; the denial alone, another missing name, other proxy refusals, a non-proxy /info refusal, an extra unrecognized line and a daemon connection error all still raise; a partial batch with a present container still raises). `test_aio_sandbox_local_backend.py` (including the strict near-miss table) and `test_aio_sandbox_provider.py` unchanged and green.
- Delete-when: the socket proxy answers `GET /info` (or the backend passes `--type container`), so the CLI never prints the denial next to a missing object.
- Upstream status: argus-specific (the socket proxy is Argus's).
- Sync 2026-12-12: upstream #8890 tears sandboxes down by id (`docker container inspect <id>`, `docker rm <id>`) and reads only Docker's `No such container: <x>` as gone. Through the socket proxy the CLI prints Podman's `no container with name or ID "<x>" found: no such container` (`rm`: "ID or name"), so every teardown stayed pending; `_is_no_such_container_error` now accepts that wording for the exact quoted target. Tests in `test_aio_sandbox_sockproxy_info_probe.py`. Delete-when also: upstream reads Podman's 404 wording. The proxy side (an engine 404 for an uncached id answered as 404, not 403) is acropolis's.


## Patch #155

**Patch #155 - The receipt ledger follows the cache-stable layout** (2026-10-24)

- Class: config-expressed (follows `prompt_cache.durable_context_volatile_at_tail` and `volatile_tail_models`, #125/#147; no new switch).
- Intent: `ToolReceiptMiddleware` inserts its hidden receipt ledger right after the system prompt. The ledger is a 2,000-character window over the newest receipts ("older receipts omitted"), so it changes on every model call, and every change made SGLang's radix cache recompute the whole conversation. The lead renders it only while a subagent result is in the turn (`delegation_only`); subagents render it always. atlas-nicholas thread 4447dd29 (2026-10-23, Ariadne): after a `task` returned, every lead call re-read 40-70k tokens (consecutive inputs first differ at message 2, the ledger, from 16:20 to 16:27 CEST), and the subagent's first-token time grew from 0.7 s to 6.4 s as its uncached tail grew to 60k. #125 moved the durable-context parts to the tail but not this ledger. Now a chain whose model has the tail layout inserts the ledger at the end of the request, before a trailing user message (the shared `message_utils.insert_at_tail`, which `DurableContextMiddleware` now uses too). Other models keep the head layout their cloud cache extends.
- Files: `agents/middlewares/tool_receipt_middleware.py` (`at_tail`), `agents/middlewares/message_utils.py` (`insert_at_tail`), `agents/middlewares/durable_context_middleware.py` (uses it), `agents/middlewares/tool_error_handling_middleware.py` (`receipts_at_tail`; the subagent builder reads its own model's layout), `agents/lead_agent/agent.py` (`build_middlewares` asks for the tail for a tail-layout model).
- Guidance (carried in `agents/middlewares/AGENTS.md` entry 15 until 2026-10-25, cut there for the chain byte budget): the ledger is inserted after the leading system messages, or, when the chain's model has the cache-stable tail layout (`prompt_cache.durable_context_volatile_at_tail` + `volatile_tail_models`), at the end of the request before a trailing user message, because its sliding window changes on every call.
- Tests: `backend/tests/test_tool_receipt_ledger_tail.py` (default stays after the system prompt; tail goes after the newest tool result; a trailing user request stays last; with 30 then 31 receipts the prompt before the ledger is identical while the ledger slid; the head layout changes the prefix, the behaviour removed; the subagent builder follows its model's layout and `build_middlewares` passes `receipts_at_tail` only for a tail-layout model). `test_tool_receipt_middleware.py`, `test_durable_context_volatile_tail.py`, `test_prompt_cache_per_model.py` unchanged and green.
- Delete-when: upstream keeps run-volatile context out of the prompt prefix (with #125).
- Upstream status: generic-upstreamable (same reasoning as #125).
- Sync 2026-10-25: code unchanged (`receipts_at_tail` is still set only inside `_build_runtime_middlewares`; upstream #7355's `ModelLengthFinishReasonMiddleware` has only `after_model`, so it does not touch the ledger layout). `agents/middlewares/AGENTS.md` is upstream's text plus one pointer line ("Argus carry: PATCHES.md #68-#156 ..."); this patch's sentence moved into the Guidance line above.


## Patch #156

**Patch #156 - A pure-read bash call counts as a read for the write gate** (2026-10-24)

- Class: config-expressed (`read_before_write.bash_reads_mark`, default false keeps upstream's read_file-only rule).
- Intent: the read-before-write gate (#3857) accepts only a `read_file` mark, so an agent that inspected a file with `sed -n '203,230p'` and then wrote a `str_replace` was blocked ("you have not read its current version"), and the whole edit call was thrown away. atlas-nicholas thread 4447dd29 (2026-10-23 15:55 CEST): a 97 s model call (6,265 reasoning tokens, a three-part edit to a 1,891-line connector), then three ranged read_file calls and the same edit again. With the switch, a successful bash call that only prints files stamps `deerflow_read_marks` for each file it printed, hashed under the same per-path gate locks (taken in sorted order) the way a ranged read_file stamps the full-file hash. Only `cat`, `head`, `tail` and `sed -n '<ADDR[,ADDR]>p'` count (`sandbox.command_classify.files_shown_by_inspection`); every other stage must grade `inspection` under #81, except a plain `echo`/`printf` separator without substitution or redirection; relative paths resolve only after an absolute `cd` in the same command; at most eight files. `grep` shows matching lines, not the file, and does not count. A failed call stamps nothing, a later change still blocks, and `classify_bash_command` itself is unchanged.
- Files: `sandbox/command_classify.py` (`files_shown_by_inspection`), `agents/middlewares/read_before_write_middleware.py`, `config/read_before_write_config.py`.
- Guidance (carried in `agents/middlewares/AGENTS.md` entry 13 until 2026-10-25, cut there for the chain byte budget): with `read_before_write.bash_reads_mark` (default off) a successful pure-read `bash` call (`cat`, `head`, `tail`, `sed -n '<range>p'` on absolute paths or after an absolute `cd`; plain `echo` separators allowed; `sandbox.command_classify.files_shown_by_inspection`) stamps `deerflow_read_marks` (a list of `{path, hash}`) under the same per-path locks, taken in sorted order; the gate reads both mark keys.
- Tests: `backend/tests/test_read_before_write_bash_reads.py` (the thread's own command verbatim; sed ranges incl. regex addresses and `$`; cat/head/tail; cd chains; grep, wc, sed substitutions, `-e`, `-i`, redirection, substitution, execution and unknown directories excluded; the cap; an edit after a sed range passes; off by default; a later change blocks; failed calls stamp nothing; a missing file is skipped; the async path). `test_command_classify.py` and the three `test_read_before_write_*` suites unchanged and green.
- Delete-when: upstream's gate accepts shell reads, or agents stop inspecting with shell commands before editing.
- Upstream status: generic-upstreamable (any agent that inspects with the shell hits the block).
- Sync 2026-10-25: code unchanged and its tests pass; this patch's sentence left `agents/middlewares/AGENTS.md` (upstream's text plus one pointer line, for the chain byte budget) and moved into the Guidance line above.
- Sync 2026-12-12: the bash read marks use upstream #8850's `read_result_reports_failure`; the `_UNINSPECTABLE_CONTENT_PREFIX` they checked is gone upstream (NameError on every marked pure-read call as merged).

## Patch #157

**Patch #157 - Telegram inbound fetches survive a slow Bot API, and a failed voice fetch says so** (2026-10-24)

- Class: argus-edit (app; `channels/telegram.py`, on top of #62's voice handler and upstream #5581's download path).
- Intent: atlas-nicholas 2026-10-24 10:21 CEST: a Dutch voice note asking for an Asana task with subtasks was answered "I couldn't transcribe that voice note. Please type it instead." It never reached STT: `[Telegram] failed to download voice note: TimedOut`, and the edge logged the webhook at 5.13 s. `get_file` and `download_as_bytearray` ran on PTB's request defaults (5 s read, 1 s pool), which are sized for Bot API method calls; `getFile` has the Bot API fetch the file from Telegram's storage before it answers, and the download then streams it. Both calls now pass `TELEGRAM_DOWNLOAD_TIMEOUTS` (connect 10 s, read 60 s, write 10 s, pool 10 s) and a `NetworkError` (timeout, reset) retries the pair once (`TELEGRAM_DOWNLOAD_ATTEMPTS = 2`). `BadRequest` subclasses `NetworkError` in PTB but means a wrong or expired file id, so it is raised at once. This is the one fetch path, so photos and documents get the same bound. The voice handler is registered `block=False`: with fetch + STT able to take a minute, a webhook held that long is redelivered by Telegram (a second turn for one note) and holds back the chat's next updates; text, photo and document handlers stay blocking (their bytes are fetched later, by the manager). A failed voice fetch replies `_VOICE_DOWNLOAD_FAILED` ("I couldn't fetch that voice note from Telegram. Please send it again.") instead of blaming transcription, which is what made this read as a Dutch STT bug, and logs the token-safe cause chain (`_describe_download_cause`) like attachments already did; the voice log had only the class name. STT failures keep `_VOICE_TRANSCRIBE_FAILED`.
- Files: `backend/app/channels/telegram.py`, `backend/app/channels/AGENTS.md`.
- Tests: `backend/tests/test_channels.py` (a timeout retries once with the download timeouts and succeeds; a second network failure raises; a `BadRequest` is not retried; a failed voice fetch replies "couldn't fetch", publishes nothing and never calls STT; the voice fetch log names `TimedOut caused_by=ReadTimeout` without the token; only the voice handler is non-blocking). Existing fakes take the timeout kwargs; `get_file` / `download_as_bytearray` call-shape assertions name them.
- Delete-when: upstream fetches inbound Telegram files with download-sized timeouts and a retry, and runs slow inbound handlers off the webhook.
- Upstream status: generic-upstreamable for the timeouts and retry (any webhook or polling stack fetching a large file hits PTB's 5 s default); the voice parts follow #62.


## Patch #158

**Patch #158 - The sandbox audit refuses a client aimed at an internal address** (2026-10-24)

- Class: argus-edit (`agents/middlewares/sandbox_audit_middleware.py`, beside #84 and #129).
- Intent: atlas-salome 2026-10-24 16:17 CEST (Cerberus `sandbox_lateral_probe` 11867, critical): the agent searched the logs, read an argus-lexis access line `10.89.0.43:33306 - "GET /lexis/people/jeroen"` and ran `curl -s http://10.89.0.43:33306/lexis/people/jeroen || curl -s http://argus-lexis/...`. 10.89.0.43 is the edge proxy (the CLIENT) and 33306 its source port. The sandbox egress guard dropped the 11 SYNs, so the boundary held, but curl has no timeout: the call hung until the shell gave up, the sandbox was recycled as an uncertain outcome, and an operator spent an hour attributing a critical page. `_internal_network_target` now refuses, before classification, a network client (`curl`, `wget`, `nc`/`ncat`/`netcat`, `telnet`, `ssh`, `http`/`https`) in command position (after assignments and exec wrappers, `timeout` skipping its duration) or opened by a substitution (`x=$(curl ...)`, `echo $(wget ...)`), when a later word of the same sub-command carries an IPv4 literal in 10.89.0.0/16 (Podman container networks) or 100.64.0.0/10 (the host's tailnet). The block names the client, the address and the network, says the call would only hang, that an address copied from a log line is most likely the client's, and to use the tool or MCP server that fronts the service or the model gate URL already in the environment. It is audited as `block`. Hostnames (`argus-<stack>-nginx:4000` is the sandbox's own model gate), loopback, other private and public addresses, and DNS names that merely embed an address (`10.89.0.4.nip.io`) pass.
- Files: `agents/middlewares/sandbox_audit_middleware.py` (`_internal_network_target`, `_pre_process`, `_build_block_message`), `agents/middlewares/AGENTS.md`.
- Tests: `backend/tests/test_sandbox_audit_middleware.py::TestInternalAddressRefusal` (the 11867 command verbatim; nc, ssh user@tailnet, assignment and argument substitutions, `timeout`, `env`, `&&`/`;` chains, httpie; the message names address, network and the way out; the tailnet label; audited as block; the async path; hostname gate, loopback, public, 10.90/192.168, grep/echo/ping/python arguments and a nip.io name pass). The rest of the suite is unchanged and green.
- Delete-when: sandboxes no longer share an address plan with the host's containers and tailnet, or the egress guard rejects (rather than drops) these packets so clients fail fast on their own.
- Upstream status: argus-specific (the ranges are this host's Podman pool and NetBird range).

## Patch #159

**Patch #159 - A URL inside a JSON string keeps the string's closing quote** (2026-10-24)

- Class: argus-edit (upstream `logging_config.py`, `_URL_REDACT_RE`).
- Intent: `UrlRedactionFilter` collapses every URL path to `/<redacted>`, and its `rest` group treats a quote as closing only before whitespace, `)` or end of string, so a quote embedded in a URL stays redacted. Inside a JSON-encoded log line the closing quote of a string is followed by `,` or `}`, so it was swallowed with the comma: the 2026-10-24 `[SandboxAudit] {"command": "... http://argus-lexis/lexis/people/jeroen", "verdict": "pass"}` line became `... http://argus-lexis/<redacted> "verdict": "pass"}`, which is not JSON, and the host tooling that parses audit lines (Cerberus attribution of a lateral-probe finding) could not read it. An unescaped DOUBLE quote now also closes `rest` before `,`, `;`, `}` or `]`. Only the double quote: RFC 3986 never allows it raw in a URL (it must be `%22`), while `'` is a legal sub-delimiter that can precede a comma inside a query, so the single quote keeps the old rule. A backslash-escaped character is consumed as a pair and never closes, so a JSON-escaped embedded quote (`\"`) stays inside the redacted span.
- Files: `backend/packages/harness/deerflow/logging_config.py`.
- Tests: `backend/tests/test_logging_config.py` (the 11867 SandboxAudit line parses as JSON after filtering with both URLs collapsed; list, object and `;` endings; an escaped embedded quote before a comma stays redacted and the line still parses; a single quote before a comma keeps the query redacted). The existing embedded-quote test (`path'quoted'`, `pa"th`, prose quoting, the urllib3 increment line) is unchanged and green, as are the channel, attachment and serper redaction suites.
- Delete-when: upstream's redactor recognises JSON string boundaries, or structured log lines stop embedding URLs.
- Upstream status: generic-upstreamable (any JSON-formatted log line carrying a URL breaks the same way).

## Patch #160

**Patch #160 - Only a person picks a subagent's model: `task` has no model-visible `model_name`** (2026-10-25)

- Class: argus-edit (`tools/builtins/task_tool.py`).
- Intent: upstream #7249 (0baa99ca9) gave `task` a model-visible `model_name` argument, so the lead model could choose the child model itself. Decision d2 (Nicholas, 2026-10-25): only a person picks a subagent's model. The parameter and its docstring entry are removed from `task_tool`, and the child model comes from the run context only: the person's web UI selection (`subagent_model_name`, authorized by `authorize_selected_model`), else the subagent's configured or inherited model. The per-thread UI controls keep working through the context. Side effect: upstream's `bind_selected_task_model` (`models/selection.py`, called in `agent.py`) finds no `model_name` field and leaves the tool unchanged, so the model is not told which child model the person chose.
- Files: `backend/packages/harness/deerflow/tools/builtins/task_tool.py`.
- Tests: `backend/tests/test_lead_agent_model_resolution.py::test_bound_task_schema_has_no_model_name` (with and without a UI selection), `backend/tests/test_task_tool_core_logic.py::test_task_tool_takes_no_model_choice_from_the_model` (new) plus upstream's three model-choice tests re-expressed with `runtime.context["subagent_model_name"]`, `backend/tests/test_tool_args_schema_no_pydantic_warning.py::test_task_tool_description_is_optional_but_discoverable` (no `model_name` property), `backend/tests/test_model_selection.py::test_selected_model_stays_out_of_the_task_schema_and_the_shared_tool` (replaces upstream's schema test).
- Delete-when: Nicholas reverses d2, or upstream gates the model's child-model choice on a person's selection.
- Upstream status: none (product decision; an upstream switch for model-chosen child models would replace it).
- Sync 2026-11-21: kept. Upstream's conflict check against a model-chosen `model_name` goes away with the argument; `test_task_tool_takes_no_model_choice_from_the_model` stays next to upstream's preflight tests.

## Patch #161

**Patch #161 - Settings > Models hides upstream's provider presets** (2026-10-25)

- Class: argus-edit (frontend only).
- Intent: upstream #6757 (e98179a9d) turned Settings > Models into a provider picker with presets (OpenAI, Anthropic, DeepSeek, Qwen, Kimi, Zhipu, MiniMax, ...): an admin pastes one API key and the model is live in every selector without a restart. Every Atlas owner is an admin of their gateway, so a preset is a one-click direct provider route outside LiteLLM and its spend tracking. Decision d10 (Nicholas, 2026-10-25): the editor offers only the custom OpenAI-compatible endpoint (point it at LiteLLM), as before #6757, and a new model starts on it. A model already saved on a preset keeps its provider in the list so it stays editable. The backend API is unchanged (a UI gate only); upstream's admin Users page (#6641) stays visible.
- Files: `frontend/src/core/models/provider-presets.ts` (NEW: `MODEL_PROVIDER_PRESETS_VISIBLE = false`, `offeredModelProviders`, `draftOnOfferedProvider`), `frontend/src/components/workspace/settings/model-settings-page.tsx` (EDITED: the editor gets the offered providers; a new draft starts on the first one).
- Tests: `frontend/tests/unit/components/workspace/settings/model-provider-presets.dom.test.tsx` (NEW: gate closed, helpers, Add model offers and saves only the custom endpoint, a preset model stays editable), `frontend/tests/unit/components/workspace/settings/model-settings-page.dom.test.tsx` (upstream's, EDITED: mocks the gate open so its preset cases still run), `frontend/tests/e2e/model-management.spec.ts` (upstream's, EDITED: fills the custom endpoint's base URL, since a new model no longer starts on a preset).
- Delete-when: Argus decides owners may add direct provider routes, or upstream gates presets behind a config flag we can set off.
- Upstream status: none (an upstream config flag for presets would replace this).
- Sync 2026-11-21: upstream's new "Fetch and add models" dialog gets `offeredModelProviders(...)` too, so presets stay hidden there; the provider picker is upstream's native select and `model-provider-presets.dom.test.tsx` reads its options.

## Patch #162

**Patch #162 - A message sent while a run streams is queued; the tab title shows a running run** (record back-filled 2026-10-25; landed 2026-08-19 as bb13d911b, the title glyph revised by f2a855b43 under #65)

- Class: argus-edit (frontend, plus one backend default).
- Intent: upstream's chat input refuses a message while a run streams ("please wait"). Here a non-empty submit during streaming is queued (`useThreadQueue`, shown by `QueuedMessages` above the input) and sent with `sendMessage` when the run ends (`processQueueNext`); an empty submit still stops the run. Only what the queue can carry is queued: inline references, explicit conversation references and staged project attachments are resolved by `submitThreadMessage`, which a queued send bypasses, so with any of those the "please wait" stands; conversation quotes ride along as hidden metadata. The tab title reads "<brain glyph> [Running] <title>" while the thread's run is loading (`formatThreadDocumentTitle`; #65 chose the glyph). The same commit turned follow-up suggestions off by default (`SuggestionsConfig.enabled` default false) and added `ask_clarification` to the skill policy's always-available builtins; that line retired 2026-10-25 with `skills/tool_policy.py` (upstream #6935, see #53).
- Files: `frontend/src/components/workspace/chats/queued-messages.tsx` (NEW), `frontend/src/core/threads/use-thread-queue.ts` (NEW), `frontend/src/components/workspace/input-box.tsx` (`onQueue`), `frontend/src/components/workspace/input-box-helpers.ts` (`getInputSubmitAction`: stop only when the box is empty), `frontend/src/components/workspace/chats/chat-page.tsx` and `frontend/src/app/workspace/agents/[agent_name]/chats/[thread_id]/page.tsx` (queue state, `processQueueNext`, `onQueue`), `frontend/src/components/workspace/thread-title.tsx` (`formatThreadDocumentTitle`), `backend/packages/harness/deerflow/config/suggestions_config.py` (default).
- Tests: `frontend/tests/unit/components/workspace/input-box-helpers.test.ts` ("keeps non-empty streaming submits as messages so they can be queued"), `frontend/tests/unit/components/workspace/thread-title.test.ts` (the running title). The queue itself has no unit test.
- Delete-when: upstream queues (or steers) a message sent while a run streams and marks a running run in the document title; the suggestions default can go once every stack config sets `suggestions.enabled` itself.
- Upstream status: none sent (generic-upstreamable UI feature).
- Sync 2026-10-25: re-applied on upstream #7249's chat page and agent chat page, unchanged in behaviour. A dequeued message is sent with `sendMessage` directly, so it skips upstream's new model-choice resolution ("use X for this turn") as well as the knowledge-scope snapshot and the project pre-create (#122), as it skipped the latter two before. The welcome-layout effect this commit had dropped from the agent page is back (see #122).
- Sync 2026-11-21: queue half RETIRED: upstream #7729 Queue and Steer replaces the client-side queue (`queued-messages.tsx`, `use-thread-queue.ts` and the queue code in the two chat pages are deleted; `input-box.tsx` is upstream's). Kept: the running marker in the tab title and suggestions off by default.
- Sync 2026-12-12: upstream #9016's two new suggestions tests build an `AppConfig` and set `suggestions=SuggestionsConfig(enabled=True)`, since suggestions stay off by default here.

## Patch #163

**Patch #163 - `browser_get_logs`, and `cdp_url: sandbox` attaches to the thread's sandbox browser** (record back-filled 2026-10-25; landed 2026-08-16 as 61aaa4644 and 1d109b9ba)

- Class: argus-edit (`community/browser_automation/`, `app/gateway/routers/browser.py`).
- Intent: (a) `browser_get_logs(severity="error"|"warning"|"all", limit=20, clear=False)` returns the browser session's recent console messages and uncaught page errors, so an agent testing a page it built can see its JavaScript errors; the session keeps ring buffers (200 console messages, 100 page errors) bound on every page it opens (`_bind_page_events`, `get_logs`). (b) `cdp_url: sandbox` (or `auto`) in the browser tool config attaches Playwright to the thread's own AIO sandbox browser: `_resolve_cdp_url` looks the thread's sandbox up through the sandbox provider (acquiring one when the thread has none) and uses its URL, and those two values also set `allow_unguarded_cdp`. The tools, `navigate_and_capture` and the live browser stream route resolve it the same way; any other value is used as before.
- Files: `backend/packages/harness/deerflow/community/browser_automation/tools.py` (`browser_get_logs_tool`, `_resolve_cdp_url`), `backend/packages/harness/deerflow/community/browser_automation/__init__.py` (export), `backend/packages/harness/deerflow/community/browser_automation/session.py` (log buffers), `backend/app/gateway/routers/browser.py` (stream route).
- Tests: none. Argus lists the tool in acropolis `docker/deerflow-backend/overlay-tools.json` and the Agora tool docs.
- Delete-when: upstream ships a browser console-log tool and a sandbox-browser CDP mode.
- Upstream status: none sent (generic-upstreamable; upstream has neither).
- Sync 2026-10-25: kept beside upstream #6913/#6731's atomic no-overwrite screenshot publish (`_publish_screenshot_no_overwrite`).
- Sync 2026-11-21: `_resolve_cdp_url` stays next to upstream #7580's `_launch_config` and `_resolve_session(runtime, cfg)`; `browser_get_logs` passes the launch config.
- Sync 2026-12-12: `browser_get_logs` joins upstream #9169's `_REMOTE_CONTENT_TOOL_NAMES` in `tool_result_sanitization_middleware.py`: console messages and page errors are text the page writes. Upstream's test that every browser tool is listed or exempted covers it.

## Patch #164

**Patch #164 - The asyncpg application URL drops libpq's `options`** (record back-filled 2026-10-25; landed 2026-08-27 as f04176f55)

- Class: generic-upstreamable.
- Intent: each Argus stack's Postgres DSN carries `options=-csearch_path=deerflow_<slug>` (libpq) so the psycopg checkpointer lands in the stack's schema. The same DSN feeds the application ORM engine, and asyncpg rejects `options` as an unexpected keyword argument. `strip_asyncpg_only_options(url)` drops the `options` pairs and keeps every other pair exactly as written (no `parse_qsl`/`urlencode`, which would turn a literal `+` into a space); `DatabaseConfig.app_sqlalchemy_url` applies it to the postgres URL. The schema reaches asyncpg through `server_settings` instead.
- Files: `backend/packages/harness/deerflow/persistence/postgres_schema.py` (`strip_asyncpg_only_options`), `backend/packages/harness/deerflow/config/database_config.py` (`app_sqlalchemy_url`).
- Tests: `backend/tests/test_postgres_schema_helper.py` (2 cases), `backend/tests/test_persistence_scaffold.py::TestDatabaseConfig::test_app_sqlalchemy_url_postgres_strips_libpq_options`.
- Delete-when: upstream's `app_sqlalchemy_url` (or its engine factory) strips libpq-only query options for asyncpg. Upstream #6917 fixes the opposite direction (it strips `+asyncpg` for psycopg) and does not cover this.
- Upstream status: none sent (small PR candidate).
- Sync 2026-10-10: the merge had lost its imports; rebuilt without `parse_qsl` (see the header's 2026-10-10 line).
- Sync 2026-11-21: wraps upstream #7619: `strip_asyncpg_only_options(normalize_asyncpg_url(...))`. Upstream owns the `postgres://` mapping now.

## Patch #165

**Patch #165 - The configured built-in tools are listed read-only** (record back-filled 2026-10-25; landed 2026-08-16 as 5312b0123)

- Class: argus-edit (one endpoint in an upstream router, a fork-owned component, small frontend edits).
- Intent: the web UI lists MCP servers but not the tools configured under `config.yaml` `tools:` (bash, file, browser, the Argus overlay tools). `GET /api/mcp/system-tools` returns each configured tool's name, group and the first paragraph of its description (resolved from its provider, else "Tool provider: <use>"), and the frontend shows them read-only. It began on Settings > Tools; since the 2026-09-23 sync (upstream #5468 deleted that page) it renders under the Capability Center's plugin gallery (`SystemToolsSection`).
- Files: `backend/app/gateway/routers/mcp.py` (`SystemToolResponse`, `SystemToolsResponse`, `get_system_tools`), `frontend/src/core/mcp/{api,hooks,types}.ts` (`useSystemTools`), `frontend/src/components/workspace/capabilities/system-tools-list.tsx` (NEW), `frontend/src/components/workspace/capabilities/plugin-gallery.tsx` (renders it), `frontend/src/core/i18n/locales/{types,en-US,zh-CN}.ts` (`settings.tools.systemToolsTitle`, `systemToolsDescription`).
- Tests: none of its own; `frontend/tests/unit/components/workspace/capabilities/mcp-plugin-manager.dom.test.tsx` mocks `useSystemTools` and the two strings.
- Delete-when: the Capability Center lists configured built-in tools itself, or Argus no longer wants the list.
- Upstream status: none sent.
- Sync 2026-10-25: the router's import conflict is resolved as a union with upstream #7207 (`get_config` plus `forget_unconfigured_mcp_oauth_tokens`).

## Patch #166

**Patch #166 - A saved tool result is read where the gateway wrote it, without starting a sandbox** (2026-10-26)

- Class: generic-upstreamable (`sandbox/tools.py` only).
- Intent: atlas-nicholas 2026-10-26 09:12 CET, "What is the status for today?" took 17.7 s. The calendar (14.3K chars) and Asana (18.6K) results were over `tool_output.externalize_min_chars`, so ToolOutputBudgetMiddleware wrote them to the thread's host outputs directory and the model read them back. The thread had no sandbox yet, so the first `read_file` started one: 3.4 s to read a file the gateway had written 2 s earlier. With a mounting provider (`uses_thread_data_mounts`) that host file is the one the sandbox shows at `/mnt/user-data/outputs/<storage_subdir>/`, so `read_file` of exactly that form is now served from the host and the async entry skips the lazy acquire. Gateway logs 2026-10-23..26: 242 sandbox starts landed inside a run's tool step (median wait 4.5 s, p90 12.5 s), 74 of them on a read-back of a saved result. The sandbox can write to that directory, so the outputs directory, the results directory and the file are opened one at a time relative to each other with `O_NOFOLLOW` (FIFOs with `O_NONBLOCK`) and only a regular file is read; any other outcome (non-mounting provider, missing file, link, FIFO, other spelling of the path) reads through the sandbox exactly as before. The `sandbox:execute` authorization still runs. A ranged read mirrors `LocalSandbox.read_file` (line endings as stored, lines end at `\n`, ranged lines joined with `\n`).
- Files: `backend/packages/harness/deerflow/sandbox/tools.py` (`_tool_results_subdir`, `_saved_tool_result_name`, `_open_saved_tool_result`, `_read_saved_tool_result`; `_read_file_from_sandbox` and `_read_file_tool_async` use them).
- Tests: `backend/tests/test_read_saved_tool_result_host.py` (sync and async reads acquire no sandbox; ranged reads equal `LocalSandbox.read_file`; start past EOF keeps the tool contract; other paths and a configured `storage_subdir`; a non-mounting provider, a missing file, a symlinked file, a symlinked results directory and a FIFO fall back to the sandbox; a denied `sandbox:execute` still errors on both entries).
- Delete-when: upstream reads saved tool results without a sandbox, or ToolOutputBudgetMiddleware stops saving results to the thread outputs directory.
- Upstream status: none sent; generic for any deployment with a mounting provider (local container AIO, local sandbox).

---
- Sync 2026-11-21: a failed read of a saved tool result returns through upstream's `_read_file_failure`, so it is stamped an error like any other failed read.
- Sync 2026-12-12: the saved-tool-result fast path passes upstream #9168's `start_column` through both calls.

## Patch #167

**Patch #167 - The command palette finds apps, projects and company tools, and the sidebar opens it** (2026-10-27)

- Class: generic-upstreamable for the `commandProviders` extension slot and the Projects group; argus for the sidebar entry's place in `workspace-nav-chat-list.tsx`.
- Intent: Nicholas 2026-10-27, "it is sometimes hard for me to find the right app": Ctrl/Cmd+K offered three fixed actions and nothing on screen said it existed. The palette now lists the stack's active projects (matched on name and the Argus slug in `presentation.argus_slug`, so "sem" finds Semantic Selectors) and any groups a browser extension contributes; Atlas's extension contributes Agora apps and company tools. An "Apps" entry after Agents opens the same dialog and shows the shortcut (icon only, with a tooltip, in the collapsed rail). The extension hook follows the upstream rule in AGENTS.md: a generic slot plus an extension, no business data in core.
- Contract: `FrontendExtension.commandProviders` (at most 8, `{id, label, icon?, items(context)}`), validated in `registry.ts` like `mentionProviders`. `core/extensions/commands.ts` loads them when the palette opens (cached 5 minutes): one 3 s deadline per provider, a failing provider drops only its group, at most 300 entries each, and an entry's `href` must be an `https:` URL without credentials (opened in a new tab with `noopener`) or a `/workspace/` path (router push). A provider may ask for `position: "start"` (before Projects; Atlas's Apps) or default after them; actions come last. Search is the palette's own (`command-palette-search.ts`, cmdk `shouldFilter={false}`): cmdk's fuzzy filter matched scattered letters ("drata" hit long app titles) and cmdk 1.1 never reorders groups (its sort looks a group up by id while the DOM carries the heading), so an exact tool match sat under weak app and project hits. Every query word must start a word of the label, description or a keyword, or occur inside the label; an exact label wins; groups order by their best match.
- Files: `frontend/src/components/workspace/command-palette.tsx`, `command-palette-search.ts`, `command-palette-store.ts` (shared open state, `useMetaKeyLabel`), `workspace-nav-chat-list.tsx`, `frontend/src/core/extensions/{contracts,registry,commands}.ts`, en/zh locale strings.
- Tests: `command-palette-search.test.ts` (real names: "drata" returns only Drata, slug and owner matches, no keyword substrings), `command-palette.dom.test.tsx` (group order, exact match first and selected, links), `frontend/tests/unit/core/extensions/commands.test.ts` (href rules, invalid/duplicate/unsafe entries dropped, failing and disabled providers, cancellation), `registry.test.ts` (provider validation), `workspace-nav-chat-list.dom.test.tsx` (the Apps entry opens the palette and shows the shortcut).
- Delete-when: upstream ships a palette extension point; the sidebar entry stays argus.
- Upstream status: none sent.

---
- Sync 2026-11-21: the palette is upstream's conversation search dialog with the apps, projects and tools of this patch on top; both sidebar rows open it.
- Sync 2026-12-12: the app-window and briefcase icons move to `ARGUS_EXTENSION_ICONS`, which `extensionIcon()` falls back to (upstream #8759 exports `EXTENSION_ICONS`).
- Sync 2026-12-20: the Apps entry is an `action` item in `argus-nav-items.ts` (order 25, after Agents) on upstream #8315's registry; it still shows the shortcut and opens the palette (`argus-workspace-nav.dom.test.tsx`).

## Patch #168

**Patch #168 - A quieter chat header: no token pill, icon-only Export and Artifacts, Browser only after the agent browsed** (2026-10-27)

- Class: argus-edit.
- Intent: Nicholas 2026-10-27, after the 2026-10-25 sync took upstream's chat header (decision d9 dropped #65's header half): "I now have the 'Open Browser Panel' and again text next to icons in the top (export, artifacts) - we should clean that up. The browser panel doesn't do anything I believe." Export and Artifacts go back to icon-only (their tooltips and aria-labels name them). The Browser trigger renders only when the browser view holds a frame, i.e. after an agent browser tool returned a screenshot in this thread, so it reopens that panel; the panel still opens by itself on a new frame. The manual live browser behind an empty panel never worked on Argus: every `/api/threads/{id}/browser/stream` WebSocket in the week to 2026-10-27 got 403, all on atlas-nicholas (7 of 7). Re-enable the empty-panel trigger if that stream is fixed. Later the same day: "Also in the top I see the 'tokens pill' lets remove that, we don't need that." Both chat pages drop the header's TokenUsageIndicator and its ContextUsageBadge fallback, and with them the per-thread `/token-usage` read that fed only that pill. `token_usage.enabled` stays on in config: it also enables TokenUsageMiddleware and the token budget, so turning it off would lose telemetry. Per-message token display (`tokenUsageInlineMode`, a local setting) is unchanged.
- Files: `frontend/src/components/workspace/browser-view/browser-trigger.tsx`, `export-trigger.tsx`, `artifacts/artifact-trigger.tsx`, `chats/chat-page.tsx` and `app/workspace/agents/[agent_name]/chats/[thread_id]/page.tsx` (pill and its query removed).
- Tests: `frontend/tests/e2e/browser-feature.spec.ts` (shown after an agent frame, hidden before, hidden when disabled), `agent-chat.spec.ts` (the agent's frame opens the panel; the trigger closes and reopens it), `argus-chat-header.spec.ts` (no token or context pill, no browser trigger without a frame; Export has no visible text), `skill-usage.spec.ts` (the panel-sharing test gets one agent browser frame so the trigger exists).
- Delete-when: Argus wants upstream's header back, or the live browser stream works on Argus (then restore only the trigger).
- Upstream status: none (deployment choice).
- Sync 2026-12-20: upstream #8237 adds a context-window ring to the composer, fed by the same per-thread token-usage read this patch removed. Neither chat page passes it the context props, so the composer shows no ring either; the header keeps upstream #8958's background-worker trigger. Upstream's `tests/e2e/context-usage.spec.ts` (the ring on a phone) is skipped, and `argus-chat-header.spec.ts` asserts no `context-usage-ring`.
- Sync 2026-12-29: upstream #9735 counts subagent tokens in the header pill while they run. Neither chat page shows the pill, so the two cases for it in `subtask-card.spec.ts` are skipped.

---

## Patch #169

**Patch #169 - Filter chips on the Chats page** (2026-10-27)

- Class: generic-upstreamable for the chip row, the page-loop filter and the origin, project and pin chips (they read only DeerFlow's own `deerflow_origin`, `channel_source`, `scheduled_task_id`, `deerflow_project_id` and `deerflow_pinned`); argus for three rules in `list-filter.ts`: an `aeacus` tag counts as Scheduled, a Telegram `chat_id` containing `:sched:` (schedule chats from before the `sched:<id>` topic of #116) counts as Scheduled, and the Builders/Artifacts chips read `argus_builder` / `argus_artifact`, which the Argus extension sets (acropolis `services/argus-deerflow-extension`, `observers/chat_marks.py`).
- Intent: Nicholas 2026-10-27, the chat list "is now lingered with different chats" (Telegram, schedules, projects, builders, artifacts) and he wants to "quickly filter through my important threads" without a large fork. On atlas-nicholas 272 of 517 chats updated in the 60 days to 10-27 were started by a schedule, Telegram or Aeacus; fleet-wide 1,225 of 2,255 (54%).
- Behavior: one `ToggleGroup` under the search box. Mine = no origin and not Scheduled; Scheduled = origin `schedule` (which #116 already gives `sched:` topics), legacy `:sched:` chat ids, or `aeacus`; Telegram = origin `im_channel` and not Scheduled; In a project = `deerflow_project_id`; Pinned/Builders/Artifacts = the boolean flag, sent to `POST /api/threads/search` as `metadata: {<flag>: true}` (exact match, no backend change). The chip lives in `InfiniteThreadsParams.listFilter`, which `fetchInfiniteThreadsPage` strips from the request and applies to every row next to the sidecar filter; with a chip it asks for full pages and stops consuming rows once the visible page is full, so `hiddenCount` and the next offset stay exact. `upsertThreadInInfiniteCache` leaves a chip-filtered list to the server, as it does for archive-filtered lists. `?show=<chip>` wins over the browser's saved chip (`deerflow.chats-filter` in localStorage, read through `useSyncExternalStore` so server render waits instead of loading All first); All clears the parameter. Search, the Active/Archived tabs and infinite scroll compose with every chip. No counts on the chips (they would need every page). Default view stays All (Nicholas, 10-27).
- Files: `frontend/src/core/threads/list-filter.ts` (new), `frontend/src/core/threads/hooks.ts` (`InfiniteThreadsParams.listFilter`, `fetchInfiniteThreadsPage`, `upsertThreadInInfiniteCache`), `frontend/src/app/workspace/chats/page.tsx`, en/zh `chats.listFilters` strings and their type.
- Tests: `frontend/tests/unit/core/threads/list-filter.test.ts` (each chip against the metadata shapes atlas-nicholas carried on 10-27; only flag chips go to the server), `infinite.test.ts` (a chip keeps fetching until the page is full and never reaches the API; a full page stops at the row that filled it; a chip-filtered cache is not prepended to), `frontend/tests/e2e/argus-chat-filters.spec.ts` (chips filter the list, Builders sends the server filter, the address carries the chip, the last chip comes back on a plain visit, All clears it).
- Delete-when: upstream ships list filters on the Chats page; the Aeacus, legacy `:sched:` and Builders/Artifacts rules then move to an extension slot if upstream offers one.
- Upstream status: none sent; candidate for the first upstream batch (decision d11, 2026-10-25) without the argus rules.

---

## Patch #170

**Patch #170 - A quarantined open-mode sandbox is retired without touching a netproxy it never had** (2026-10-28)

- Class: argus-edit (harness; `LocalContainerBackend.complete_absent_teardown`). Extends #142.
- Intent: after an uncertain shell outcome the provider recycles the sandbox and keeps its quarantine record (`sandbox-quarantine/`) until a later create proves the container absent: `_create_sandbox[_async]` -> `_retire_absent_quarantine` -> `_complete_quarantined_teardown` -> `complete_absent_teardown`. That last step retried the restricted-mode teardown strictly in every mode (`docker stop` and `docker rm -f` of `deer-flow-netproxy-<digest>`, then two `docker network rm`). The per-stack socket proxy refuses those names (`sockproxy: containers.stop: deer-flow-netproxy-... is not one of this stack's sandboxes`), so the strict cleanup raised, the record stayed and every new sandbox in that thread failed until the user moved to another thread. #142 fixed the recycle's own destroy by reading the sandbox's labels, but here the container is gone, and #142's predicate keeps the cleanup for an absent sandbox. Seen after #142 on atlas-nicholas 2026-10-26 11:02-11:04 CET (18 refusals) and atlas-daeun 2026-10-27 09:36-10:04 CET (19 refusals, thread 9a38e323, sandbox 2d29ba9b54e63aeb); the recycle itself stopped the container cleanly both times. `_absent_sandbox_may_hold_restricted_resources` now decides: a restricted-mode process keeps the strict cleanup unchanged. An open-mode process never creates a sidecar or networks and its create path never consults them, so it lists the sidecar's fixed name (`docker ps -a --filter name=<proxy>`; the socket proxy allows the list and filters it to the stack's prefix) and runs the strict cleanup only when that exact name is listed, i.e. a sidecar left by an earlier restricted-mode process. A failed listing (non-zero exit, timeout, missing CLI) keeps the cleanup. Each skip logs one info line, "Retiring open-mode sandbox <id> without restricted cleanup".
- Records written before this patch: the record carries no mode and the decision reads only the process mode and the listing, so the next create in that thread retires an existing record by itself. No manual clearing is needed after rollout.
- Limit: in an open-mode process, networks left by an earlier restricted-mode process whose sidecar is already gone are no longer retried here (a network listing is not on the socket proxy's allowlist, so there is nothing to ask). Only a restricted-to-open configuration switch with a partly failed teardown leaves them, and they do not affect open-mode creation.
- Files: `backend/packages/harness/deerflow/community/aio_sandbox/local_backend.py`.
- Tests: `backend/tests/test_aio_sandbox_quarantine_open_mode_retire.py` (the daeun sidecar name; open-mode absent teardown issues only the listing, no refused call, and releases its port; a longer or prefixed lookalike name does not count; restricted mode stays strict and lists nothing; an exactly listed sidecar stays strict behind the proxy and is removed on a raw engine; a failed listing keeps the cleanup; through the provider, the next create retires an open-mode record behind the proxy, a still-running open-labelled container is stopped and its record retired in the same call, and a restricted-mode record is kept when its sidecar stop is refused). The six open-mode cases fail on the base. `test_aio_sandbox_local_backend.py`, `test_aio_sandbox_sockproxy_info_probe.py`, `test_aio_sandbox_provider.py` and `test_quarantine_retire_race_regression.py` unchanged and green.
- Delete-when: as #142 (upstream records the provisioned mode where an absent sandbox can still be judged, or treats a refused sidecar teardown as absent for open-provisioned sandboxes).
- Upstream status: generic-upstreamable together with #142.

---
- Sync 2026-12-12: upstream's `test_aio_sandbox_spawn_ports.py` stubs this patch's sidecar listing.

## Patch #171

**Patch #171 - Slack relay transport for a router-held Slack app** (2026-11-07)

- Class: argus-edit (backend: `app/channels/slack.py` `_start_relay`, `relay_event`, `_new_web_client`, `_handle_message_event`'s relay delivery and bool return, the `receive_file` relay guard, `_slack_bot_label`; `app/channels/service.py` `_is_slack_relay`, `channel_owner_emails_from_config`, `_channel_has_credentials`; `app/gateway/routers/channels.py` `POST /api/channels/slack/relay`; `config.example.yaml`). Amends #22 (bot label) and #113 (owner lock).
- Intent: every colleague's Atlas gateway goes behind ONE shared Slack app (acropolis `docs/specs/slack-agents.md`). A bot token for a workspace app can post in every conversation the app is in, read every channel it was invited to and look up every member, so no gateway may hold it: one internal service, `argus-slack-router`, holds the app's bot and app tokens and the Socket Mode connection and serves each gateway a narrow, audited subset of the Web API checked against what that stack's owner started (`services/slack-router/src/policy.py`). The gateway's Slack adapter therefore needs a transport with no Slack credentials and no socket.
- Behavior: `transport: relay` with `relay_url` and `relay_token`. `start()` builds the operator WebClient as `WebClient(token=relay_token, base_url=relay_url)` through `web_client_factory` (a trailing `/` is added: slack_sdk urljoins the method name) and still runs `_initialize_operator_web_client`, so the bot user id comes from the router's synthetic `auth.test` (`user_id`); it creates no `SocketModeClient` and otherwise starts as Socket Mode does (threadsafe intake, running, outbound subscription); `bot_token`/`app_token` are not read; `stop()` needs no socket client. Per-connection WebClients get the same `base_url`. `relay_event(envelope, argus)` runs the envelope's `message`/`app_mention` event through `_handle_message_event` (with the envelope's `team_id`) on a worker thread, as the SDK callback does, minus the socket ack, and returns whether it became a queued inbound message. A relayed event skips `allowed_users` (the router authorized the sender), carries `tier`, `trigger_user` and `persona` in `InboundMessage.metadata`, runs `tier_agents[tier]` as `InboundMessage.agent_name` (a missing tier keeps the channel default), and counts as a channel command only in the `dm` tier (in a channel thread `/memory` or `/agent use` would act on the owner's state; there it stays chat text). An unknown or missing tier is refused, so a malformed delivery never falls back to the owner's full default agent. The router's `owner_user_id` (a Slack id) is ignored; the web owner comes from `owner_email`. `receive_file` on the relay transport never downloads: the WebClient token is the router key, which must not reach files.slack.com, and the router does not proxy downloads, so attachments become an "(files are not relayed)" notice. `POST /api/channels/slack/relay` takes `{"envelope": {...}, "argus": {...}}`, is guarded by the internal token exactly like `/api/channels/{name}/notify` (403), answers 503 without the channel service, 404 unless the Slack channel is running on the relay transport, else `{"accepted": bool}`. `channels.slack.owner_email` is honoured with `transport: relay` and no `allowed_users` (only for slack); the disabled-with-credentials hint looks for `relay_url`/`relay_token` instead of the Slack tokens.
- Web API methods the adapter calls on the relay transport (the router allowlist must cover them): `auth.test` (only without `bot_user_id`), `chat.postMessage` (answers, the "Working on it" ack, connect replies), `chat.delete` (#23 ack cleanup), `reactions.add` (eyes, white_check_mark, x), `reactions.remove` (#23 eyes cleanup), `conversations.replies` (#22 hydration; slack_sdk sends it as HTTP GET), and `files.getUploadURLExternal` + `files.completeUploadExternal` (`files_upload_v2`; the bytes go by POST straight to the pre-signed upload URL Slack returns, without a token, so that one request does not pass the router).
- Not done: `argus.action: stop` is refused (returns False and logs). The channel manager has no cancel path for a channel-started run: Slack waits on `runs.wait` with `on_disconnect: continue` and nothing maps (chat_id, thread_ts) to a run id. A follow-up would look up the bound thread in the channel store and cancel its active run through the Gateway's `POST /api/threads/{id}/runs/{run_id}/cancel`.
- Why carry (not config, MCP, skill or overlay): a channel transport lives inside the adapter (socket lifecycle, WebClient construction, the event handler); the overlay has no channel seam (it adds tools and middleware, not channel transports); and `app/channels/` is rewritten at every upstream sync, so overlay anchors into it would drift. The router itself, its policy and its keys stay in acropolis.
- Files: `backend/app/channels/slack.py`, `backend/app/channels/service.py`, `backend/app/gateway/routers/channels.py`, `config.example.yaml`. (`backend/app/channels/AGENTS.md` is at its 49,152-byte guidance budget, so the relay transport is documented here and in the adapter's docstrings.)
- Tests: `backend/tests/test_slack_relay.py` (relay start builds no Socket Mode client and gives the WebClient `base_url` with the trailing slash and the router key, the bot user id from the router's `auth.test`; Slack tokens are ignored and a missing token or non-HTTP URL does not start; stop without a socket; per-connection clients use `base_url`; Socket Mode clients get none; `relay_event` publishes the inbound message with tier, trigger user, persona, team id and the tier's agent, and the eyes reaction and ack go through the router client; a tier missing from `tier_agents` keeps the default; relay skips `allowed_users` while the unrelayed handler still honours it; commands only in the `dm` tier; unknown or missing tier, unknown action, bot traffic, other event types and empty text publish nothing; stop is not applied and logs why; refused outside relay mode; relayed files are not downloaded; `owner_email` with relay only for slack; relay credential keys; the route: 403 without or with a wrong internal token, 200 hands envelope and argus to the channel, `accepted: false` passed through, 404 unless running on the relay transport, 503, 422 without `argus`, and one end-to-end request into a real relay channel). `backend/tests/test_channels.py` `TestSlackThreadContext` (Pythia keeps its name through `bot_profile.name`; username, then `bot_profile.name`, then "a bot"; odd shapes and blank names; the label is capped). 29 of the new cases fail on the base.
- Delete-when: upstream ships a Slack transport that takes events from an external dispatcher and a configurable Web API base URL, or Argus gives each gateway its own Slack app again (rejected in acropolis `docs/DECISIONS.md`, 2026-11-07).
- Upstream status: none sent; the `base_url` plumbing and the bot label are generic, the relay route and tiers are Argus-specific.

---
- Sync 2026-12-12: upstream #9043 replaces the channel registries with `catalog.CHANNEL_DEFINITIONS`; the relay credential keys now sit in front of the catalog's credential fields in `_channel_has_credentials`.

## Patch #172

**Patch #172 - Scheduled runs into the owner's Slack DM, one thread per run** (2026-11-07)

- Class: argus-edit (backend: `app/channels/slack.py` `SlackOwner`, `owner_conversation`, the root post and `_bind_root_post` in `send`, the synthetic-topic guard in `fetch_thread_context`; `app/channels/manager.py` the non-streaming final send's report; `app/gateway/routers/playbooks.py` the slack branch, `_slack_owner_dm`, `_root_chats`) plus argus-additive `app/channels/_delivery_outcome.py`. Amends #22, #45 and #52. Phase 2 of Atlas in Slack (acropolis `docs/specs/slack-agents.md`).
- Intent: people-facing scheduled runs move to Slack. Before this patch a fire with `channel: slack` answered 409: Slack bindings are topic rows only (every Slack message is threaded), so the #52 root-row lookup found nothing, and Chronos recorded the run `skipped` (silent loss). The gateway has no authoritative owner DM either: an owner who never DMed Atlas has no row. Had a run started, its answer (no `thread_ts`) would have posted top-level while the binding stayed `(slack, DM, sched:<id>)`, so a reply under the answer started a new thread hydrated from Slack; #22 hydration called `conversations.replies` with `ts="sched:<id>"` on every run; and a refused post was swallowed by `Channel._on_outbound` and reported `delivered`.
- Behavior:
  - `SlackChannel.owner_conversation() -> (SlackOwner | None, error)`: one call of the router's synthetic `argus.owner` through the relay WebClient (`api_call`, POST, 10 s cap). The router answers `{"ok": true, "enabled", "user_id", "dm", "channels"}` even when Slack is not enabled for the stack. A refusal gives the router's error code; no answer (connection, timeout, an error with no code) gives `router_unreachable: ...`. Unknown channel names are dropped. No Slack scope, email or directory method reaches the gateway.
  - Fire route, `channel: slack` on the relay transport only: the chat is the owner's DM from `argus.owner` (`chat_id = dm`, `user_id = U...`), with `metadata.tier = "dm"` (parity with relayed DMs) and `metadata.user_id`. 409 with a reason when Slack is not enabled for the stack, the router has no DM for the owner, or the router refused; 503 when the router did not answer (Chronos records an error, not "not onboarded"). Everything after is the existing path: `history: none` drops `slack:<DM>:sched:<id>`, `report_url`, `unattended`, the playbook metadata. Slack on Socket Mode keeps the root-row lookup.
  - `SlackChannel.send` on the relay transport: an outbound without `thread_ts` (only synthetic inbounds produce one: a fire, a #14 notify, their error replies) posts as a new top-level message (the router allows that only in the owner's DM), then binds `(slack, DM, root_ts)` to the outbound's `thread_id` in the channel store, the way Feishu's `_remember_thread_mapping` aliases its cards. The binding is best effort (logged, never raised) and sits outside the retried post, so a store error cannot post twice. `msg.thread_ts` becomes `root_ts` only after the reaction and ack block, so Atlas's own root gets no check mark and the attachments `_on_outbound` sends next land in the root's thread. A reply under the root arrives with `thread_ts = topic_id = root_ts` and continues the run's thread: `fresh` gives a new thread per run with each root aliased to its own run, `own` aliases every run's root to the schedule's one thread, a connector wake (`hook:` topic) aliases its root to the hook thread, and a fire without a topic binds the DM's root row as before.
  - `fetch_thread_context` returns "" without a call unless the topic is a Slack ts (`^\d+\.\d+$`): `sched:<id>`, `hook:...` and other synthetic topics are not Slack threads.
  - A refused or failed Slack post records Slack's (or the router's) error code, else the exception type, on the outbound's metadata (`argus_delivery_error`) before re-raising, and "no Slack web client" when there is no client to post with. The manager's non-streaming final send reads it back after `publish_outbound` (the final answer is dispatched inline) and reports `failed` with `"slack post failed: <code>"` and the text instead of `delivered`. Only Slack sets the key, so Telegram reporting is unchanged.
- Not done: a busy own-thread fire's "Queued behind another request" and "thinking..." progress notes also have no `thread_ts`, so on Slack they post as top-level DM messages of their own (each bound to the run's thread), as they post as separate messages on Telegram. No Slack agent-session rename for a bot-started root (unverified whether Slack's agent view shows one). No pruning of `slack:<DM>:<ts>` aliases (one per delivered run).
- Why carry (not config, MCP, skill or overlay): the root post and its binding live in the adapter's send path and the fire route's chat discovery is in this fork's router (#30); the overlay has no channel seam and `app/channels/` is rewritten at every sync. The policy (who the owner is, which channels they want) stays in the acropolis router.
- Files: `backend/app/channels/slack.py`, `backend/app/channels/manager.py`, `backend/app/channels/_delivery_outcome.py` (new), `backend/app/gateway/routers/playbooks.py`.
- Tests: `backend/tests/test_slack_root_delivery.py` (new, 31 cases: `argus.owner` asked once through the relay client, channels filtered, a disabled stack read, refusal, unreachable, HTTP error without a code, malformed answer, timeout, Socket Mode; an outbound without `thread_ts` posts a root and binds `slack:<DM>:<root_ts>` with the owner's user id, no check mark on the root; attachments follow into the root's thread; a failing store write neither raises nor reposts; a threaded outbound binds nothing; an outbound without a thread binds nothing; Socket Mode binds nothing; a refused post records the router's code through `_on_outbound`; no web client; synthetic topics make no `conversations.replies` call and a real ts still does; the fire route publishes into the owner's DM with tier, user, topic, `unattended` and `report_url` and reads no store rows; not enabled, no DM and a refusal are 409, unreachable is 503, each with its reason; Slack on Socket Mode keeps the root-row lookup; `history: none` drops only `slack:<DM>:sched:<id>`; end to end with a real manager, relay channel and JSON store: fire, root post, alias, `delivered` with `chat_id = D...`, then a relayed reply under the root runs in the same thread and is answered in the root's thread; a refused final post reports `failed`). The file does not import on the base (`SlackOwner`).
- Delete-when: upstream's Slack adapter binds the platform thread a proactive message starts to the run's thread and its scheduled tasks can address a Slack user's DM, or Argus moves scheduled delivery out of the channel pipeline.
- Upstream status: none sent; the synthetic-topic guard and the truthful report are generic, the router lookup is Argus-specific.

---

## Patch #173

**Patch #173 - `channel: notify` follows the person's notification preference** (2026-11-07)

- Class: argus-edit (backend: `app/channels/manager.py`, the mirror publish in the non-streaming final send; `app/gateway/routers/playbooks.py` `_resolve_notify`, `_NotifyPlan`, the `notify` branch and the `PlaybookFireResponse` fields) plus argus-additive `app/channels/_delivery_outcome.py` (`MIRROR_KEY`, `mirror_outbounds`). Builds on #172.
- Intent: a schedule (or a connector wake, which fires through the same route with `prompt_text`, #51) says "wherever this person wants notifications" instead of naming a channel, and the preference can change without editing schedules. The preference lives in acropolis (`argus_meta.slack_router_stacks.notify`, `slack|telegram|both`) and the router alone interprets it, answering `argus.owner` with an ordered `channels` list (`["slack"]`, `["telegram"]`, `["slack", "telegram"]`). The gateway only executes that list, so the policy is not duplicated in the fork.
- Behavior:
  - `channel: notify` is resolved once per fire, before chat discovery, from the same `argus.owner` call #172 makes (the answer is reused for the DM, so the router is asked once). `["slack"]`: the #172 path (409 when Slack is not enabled or the owner has no DM). `["telegram"]`: today's Telegram path, unchanged (`history: none` drops the Telegram `sched:` topic). `["slack", "telegram"]`: the Slack path, and the inbound message names the Telegram root chats (root rows only, #52) under `metadata.argus_mirror = {"channel": "telegram", "chat_ids": [...]}`; no Telegram channel or no root chat just means no mirror.
  - Falls back to Telegram when the router did not answer, refused (`ok: false`), named no channel, or Slack is not running on the relay transport. When the resolved channel is Telegram and no Telegram channel runs on the stack: 409 with the resolution in the reason (`channel notify resolved to telegram (...), but no telegram channel is running on this stack`).
  - The response's `channel` is the channel the run was published on; `resolution` says how `notify` was resolved (`argus.owner: slack, telegram`, `argus.owner failed (router_unreachable: ...); fell back to telegram`, ...; null for an explicit channel) and `mirror` lists `["telegram"]` when the final answer is mirrored. The delivery report (#45) names the channel actually used (`msg.channel_name`) and its chat.
  - Manager, non-streaming final send: after the primary outbound, one text-only `OutboundMessage` per mirror chat (`channel_name="telegram"`, the run's `thread_id`, no `thread_ts`, no attachments, `metadata.argus_mirror_of`), then the report. The mirror is published whether or not the Slack post succeeded: the person asked for both, and a refused Slack post (reported `failed`) should not also cost them the Telegram copy. Silent and refused-markup turns publish nothing, so they mirror nothing. The mirror binds nothing, so a Telegram reply to it lands in that chat's main thread, not the run's (documented limitation), and attachments stay on Slack.
- Why carry: the resolution belongs where the fire route discovers the chat (#30, a fork router) and the mirror where the manager publishes the final answer; the overlay has no seam at either. Resolving in Chronos instead was rejected in acropolis (it would need a router key there, a Telegram token for the mirror, and duplicate lookups in connector wakes and atlas-mcp).
- Rollout note: an old gateway answers `channel: notify` with 404 ("Channel notify is not running"), which Chronos records as skipped, so the acropolis plan has Chronos translate `notify` to `telegram` (`CHRONOS_NOTIFY_RESOLUTION`) until every gateway runs this patch.
- Files: `backend/app/gateway/routers/playbooks.py`, `backend/app/channels/manager.py`, `backend/app/channels/_delivery_outcome.py`.
- Tests: `backend/tests/test_notify_channel.py` (new, 23 cases: notify to slack delivers into the owner's DM with one router call and no mirror; notify to telegram takes the Telegram path, `history: none` included; both names the Telegram root chat as the mirror and skips topic rows; both without a Telegram chat or channel is not an error; router unreachable, refused, no channel named, Slack not running and Slack on Socket Mode fall back to Telegram with the resolution; Telegram with no Telegram channel is 409 with the reason, also after a fallback; notify to slack without a DM is 409 like `channel: slack`; an explicit channel never asks the router; `mirror_outbounds` builds text-only copies without a thread and ignores anything else; end to end with a real manager, relay channel and JSON store: both posts the Slack root, mirrors the final text to the Telegram root chat without binding it, and reports `delivered` on slack with the DM; a silent turn mirrors nothing; a refused Slack post still mirrors and reports `failed`). `backend/tests/test_slack_root_delivery.py`: the slack fire's response carries `resolution: null` and `mirror: []`. The new file does not import on the base (`MIRROR_KEY`).
- Delete-when: with #172, or when upstream's scheduled tasks resolve a per-user delivery preference themselves.
- Upstream status: none (Argus-specific: the preference and the router are acropolis's).

---

## Patch #174

**Patch #174 - Public tier for Slack channel threads: image-held tier policy, thread-bound tier, run-tier header** (2026-11-08)

- Class: argus-edit (backend: `app/channels/slack.py` `relay_event`, `_restricted_tier_agent`, `relay_capabilities`, the `_parse_tier_agents` docstring; `app/channels/manager.py` the tail of `_resolve_run_params`; `app/gateway/services.py` `_CONTEXT_RUNTIME_ONLY_KEYS` and the admission call in `start_run`; `app/gateway/routers/threads.py` `_SERVER_RESERVED_METADATA_KEYS`; `app/gateway/routers/channels.py` `GET /api/channels/slack/relay/capabilities`; `packages/harness/deerflow/agents/lead_agent/agent.py` tier lookups in `build_middlewares` and `_assemble_lead_agent`; `packages/harness/deerflow/mcp/interceptors.py` one append after the custom loop; `config.example.yaml`) plus argus-additive `packages/harness/deerflow/agents/tier_policy.py`, `packages/harness/deerflow/agents/middlewares/tier_tool_guard_middleware.py` and `packages/harness/deerflow/mcp/run_tier.py`. Amends #171 (a restricted tier never falls back to the channel default) and #43/#53 (the schedule union and the agent ceiling no longer bound a tiered run). Phase 3a of Atlas in Slack (acropolis `docs/specs/slack-agents.md`; design `phase3a-design.md` sections 3 and 4).
- Intent: in a channel thread any colleague can read Atlas's answer and steer the next turn, so the run must not reach the owner's mail, calendar, memory or personal knowledge, and no edit the stack's citizen can make (their fork owns `config.yaml`, the agent configs, `extensions_config.json`, `mcpInterceptors` and the gateway Quadlet's env and mounts) may widen it. Before this patch a public relay event would have run `tier_agents.public` (the template ships `atlas`) or, without it, the channel default (also `atlas`) with every tool; `session.context` from `config.yaml` was merged before the identity keys and forwarded `memory_mode`, `allowed_tools`, `subagent_enabled`, `is_bootstrap` and `user_email` (a personal Pythia caller token); memory, `describe_skill`, project document and task-continuity tools and `update_agent` were appended after the only tool ceiling (the citizen-editable agent `allowed_tools`, unioned with a schedule list); and continuing the thread in the web UI would have run with full tools, with the next public turn posting that history into the channel.
- Behavior:
  - **Policy** (`tier_policy.py`): `argus-tier-policy.json` at the hard-coded `/app/backend/.venv/lib/python3.12/site-packages/` (the `tools_proxy.py` root), shipped by the acropolis overlay image; never an env var, config key or mount. Version 1: top-level `version`, `tier_only_tools`, `tiers.{public|private}` with `agent` (required), `tools` (required), `mcp_servers` (key to http(s) URL), `memory_mode` (`off`|`read-only`, default `off`), `subagents` (must be false), `skills` (default `[]`), `pythia_ring_max` (default `internal`), `strip_context` (`user_email` and `allowed_tools` always added), `disable_clarification` (default true), `silence_token` (parsed, unused by the gateway), `prompt` (`str.format_map` placeholders `{persona}`, `{channel_label}`, `{audience}`, `{trigger_user}`). Other top-level keys (the shipped `_comment` array) are ignored, and `_`-prefixed tier keys are ignored without a warning. A missing, unreadable or invalid file or an unknown version gives no policy; a bad tier entry refuses that tier only. Cached on (path, mtime, size), so every load sees an edited, replaced or removed file. No event-loop code touches the file: run admission, a restricted run's MCP call, the relay's tier check and the capability probe check and read it in a worker thread (`asyncio.to_thread`); the channel manager, synchronous on the loop, reads only the policy the relay just loaded (`cached_policy_for`; admission re-checks the file), and the MCP interceptor builder reads the last recorded presence (`last_known_tier_policy_file_present`, one `stat` only before any check ran). `owner` (no tier) and `dm` are unrestricted; any other tier, unknown values included, needs a policy.
  - **Relay**: a restricted tier needs a `tier_agents` entry (the stack's opt-in), a policy and the policy's agent on the stack; it then runs the policy's agent (a different `tier_agents` value is logged and ignored). Anything missing refuses the event (`accepted: false`, no eyes, no ack). `dm` keeps #171's behaviour. The tier rides `metadata.argus_tier`; the router block's `audience` and `channel_label` ride the metadata next to `trigger_user` and `persona`.
  - **Manager and admission**: `apply_tier_policy` overrides (never `setdefault`) in every carrier: `agent_name` = the policy agent, `memory_mode`, `subagent_enabled` false, `is_bootstrap` false, the strip list popped; in the runtime carriers `argus_tier` and `disable_clarification`. The manager also puts the four prompt variables under `argus_tier_vars` (internal-only, runtime-only like `argus_tier`, so a browser cannot supply them). It is the last write in `_resolve_run_params` and, in `start_run`, runs after the context merge and the internal-key strip, before knowledge-scope admission. `argus_tier` is a runtime-only, internal-only context key, so no browser or PAT client can set it.
  - **Thread-bound tier**: admission takes the strictest of the run's context, its configurable section and the thread's metadata. A tiered run stamps `argus_tier` into the thread row (`update_metadata`, unscoped, no recency bump; run metadata carries it into a row the run creates). The key is in `_SERVER_RESERVED_METADATA_KEYS`, so thread create and PATCH strip it. A run on a stamped thread from any caller (web UI, Chronos, atlas-mcp) is restricted; with no valid policy it is refused with 403. The thread row is read unscoped (a NULL-owner row counts) and only when the image ships the policy file: an image without it is a broken build, equivalent to a pre-#174 rollback, and the gate keeps upstream's "admission never blocks on a hanging thread store" tests unchanged. A store error propagates (the run fails), it never reads as "no tier".
  - **Assembly**: memory, subagents and bootstrap off (bootstrap raises), skills from the policy, skill auto-routing skipped, the Pythia ring clamped to `pythia_ring_max`, the agent forced to the policy's. The tool filter runs after every append path (base `agent.py` lines: memory tools `:1496`, `describe_skill` `:1494`, project documents `:1497`, task continuity `:1498`, `update_agent` in `extra_tools` `:1461`, the schedule union in `extra_allowed` `:1122`; the bootstrap branch `:1313-1317`) and before authorization (`apply_tool_authorization`, `:1500`): an in-process tool needs its name on the list and no `<mcp key>_` prefix; an MCP tool needs its name on the list and its server, looked up by name in the deployment extensions config (never the personal one), at an allowlisted URL. Nothing is deferred (no `tool_search`). Middleware-declared tools are narrowed to the ceiling, `TierToolGuardMiddleware` is the outermost tool wrapper (an error ToolMessage for any name outside the bound set), `verify_tier_tool_view` fails the build if any bound or declared tool falls outside, and `policy.prompt` follows the system prompt, rendered with `format_map` over the run's `argus_tier_vars` (values whitespace-collapsed, 200 characters at most, inserted verbatim; a missing or unknown placeholder renders empty, so a later web run gets blanks); a prompt `format_map` cannot render (a stray brace, a positional field, an attribute or index error) is appended as written with a warning, never a failed or unrestricted build. An owner/dm build drops `tier_only_tools`.
  - **MCP interceptor** (`run_tier.py`): appended after the custom `mcpInterceptors`, so it runs closest to the transport. Every HTTP/SSE call gets `X-Argus-Run-Tier: <tier>` (`owner` without one), replacing a static header of any spelling; a restricted run's call to a server outside the policy (or with no policy) raises `ToolException`, and an allowed one drops any `X-Pythia-Caller-Token` an earlier interceptor added (the overlay's `argus_caller_token` mints it from the stack email, not from the run context, so stripping `user_email` alone would not withhold it). Registered only when the policy file exists: without it no run can be tiered, and an absent header already means `owner` to atlas-mcp and kb-api. This also keeps upstream's exact interceptor-list tests unchanged.
  - **Probe**: `GET /api/channels/slack/relay/capabilities`, internal token (403), 503 without the channel service, 404 off the relay transport: `{"tiers": ["dm", "public"], "policy": {"version": 1, "sha256": "...", "public_agent": "atlas-slack-public", "agent_present": true}}`; `tiers` lists what `relay_event` accepts now, `policy` is null without a valid file. A pre-#174 gateway answers 404.
- Not done (phase 3a follow-ups): `action: stop` is still refused (no channel run cancel), no purge, no untrusted-content wrapping of #22 hydration for non-dm tiers, no `argus_slack_channel`/`argus_audience`/`shared_context` thread metadata, and `private` is refused until a policy defines it (phase 3b). `silence_token` needs no gateway code: the router drops a channel post that is exactly the token.
- Why carry (not config, MCP, skill or overlay): the ceiling has to hold where the citizen's own files cannot reach, and the only such inputs are the image and the gateway code. The relay's agent choice, the manager's run context, run admission, thread metadata, lead-agent assembly and the MCP interceptor chain are all upstream code paths with no extension seam that runs last; the overlay can ship the policy file and tools but cannot reorder assembly or admission.
- Files: `backend/packages/harness/deerflow/agents/tier_policy.py`, `backend/packages/harness/deerflow/agents/middlewares/tier_tool_guard_middleware.py`, `backend/packages/harness/deerflow/mcp/run_tier.py`, `backend/tests/blocking_io/test_tier_policy_offloop.py` (new); `backend/app/channels/slack.py`, `backend/app/channels/manager.py`, `backend/app/gateway/services.py`, `backend/app/gateway/routers/threads.py`, `backend/app/gateway/routers/channels.py`, `backend/packages/harness/deerflow/agents/lead_agent/agent.py`, `backend/packages/harness/deerflow/mcp/interceptors.py`, `config.example.yaml`.
- Tests: `backend/tests/blocking_io/test_tier_policy_offloop.py` (new, 5 cases under the strict Blockbuster gate with a real policy file: admission of a tiered and an untiered run, a restricted and an owner MCP call, the capability probe, and the manager applying the relay-loaded policy; the server list and agent lookups are stand-ins that read a real file, so either moving back onto the loop trips the gate too). `backend/tests/test_slack_public_tier.py` (new, 59 cases: the cached views never touch the disk and follow a removed file, the manager with a cold cache leaves the policy to admission and still forwards the prompt variables, missing, invalid and wrong-version files, `_comment` and `_`-prefixed keys ignored, the prompt's placeholders rendered from the router block, blank when absent, values inserted verbatim and capped, unknown placeholders blank, five unrenderable prompts appended as written, a broken prompt still builds restricted, one bad tier entry, missing tier or tools, a valid file parsed and hashed, the cache following the file, tier ranking and URL normalization, the ring clamp; a public event runs the policy agent over `tier_agents.public: atlas` and carries the router's prompt variables, is refused without a policy file, without `tier_agents.public` (dm still runs) and without the policy agent, and private is refused; the manager overrides a citizen `session.context`/`session.config` adding memory, subagents, bootstrap, `allowed_tools` and `user_email` and leaves dm alone; through `start_run`: an internal public run with those citizen keys is restricted and stamps the thread, a later web run by the owner on that thread naming `dm` is restricted too, a NULL-owner stamped thread is restricted, a stamped thread with an invalid policy file or no public entry is 403 for web and internal runs, a client's `argus_tier` in context or run metadata is dropped, thread create and PATCH cannot set or clear the key, a run-created row is stamped; assembly binds only the ceiling (no bash, task, update_agent, gmail, memory, personal MCP or in-process `pythia_query` lookalike; no tool_search; memory, skills and subagents off; guard outermost; platform prompt appended), the policy agent wins over the context, an aliased `pythia` server is dropped, tiered bootstrap and a missing policy fail the build, the final assertion fires on a leaked tool, declared tools are narrowed, owner runs drop tier-only tools, the guard refuses sync and async; the interceptor runs after a citizen interceptor and overrides its header and a static `x-argus-run-tier: dm`, drops a minted caller token from a public call but not a dm one, refuses gmail, an unknown tier, a personal server at the pythia URL and an aliased key, labels owner and dm calls, and is not registered without a policy file; the probe answers with the policy, 403 without the token, offers no public tier without a policy, the agent or the opt-in, and is 404 off the relay transport). `backend/tests/test_slack_relay.py`: the public tier runs the policy agent and private is refused; the commands test runs with a policy. The new file does not import on the base (`deerflow.agents.tier_policy`).
- Delete-when: never as a whole: the tier ceiling is Argus policy. Upstream run tiers or a last-run assembly and interceptor hook would let most of it move into the overlay.
- Upstream status: none sent (Argus-specific).
- Patch #175 (2026-11-09): `owner` is now a restricted tier (a channel run its owner triggered) instead of the name for "no tier"; a run without a tier still sends `X-Argus-Run-Tier: owner` and is unrestricted, and only `dm` is unrestricted by name. The interceptor's restricted-call check returns whether to withhold the caller token, so the owner tier keeps the owner's identity on servers outside the policy's list. `_restricted_tier_agent` returns `(accepted, agent, why)`.

---

## Patch #175

**Patch #175 - Owner tier for Slack channel runs, with taint gating** (2026-11-09)

- Class: argus-edit (backend: `app/channels/slack.py` `SLACK_RELAY_TIERS`, `_default_agent_name`, `_restricted_tier_agent`, `_relay_capabilities`, `_turn_private_client` and its use in `send`/`send_file`; `app/channels/manager.py` the non-streaming final send; `packages/harness/deerflow/agents/lead_agent/agent.py` the agent, memory, memory-tool, skills and deferral lines; `config.example.yaml`) plus argus-additive changes to #174's `tier_policy.py`, `tier_tool_guard_middleware.py` and `mcp/run_tier.py`. Builds on #174.
- Intent: cross-owner steering is gone, so every channel run is triggered by the Atlas's own owner. The owner should act with their own tools in a channel (an Asana task, a GitHub issue, a Gmail draft) and read their private data, but an answer built from private data must not land in the channel unreviewed, and injected channel text must not turn a private read into a write or a web search.
- Behavior:
  - **Policy** `tiers.owner` (version 1, no `agent`/`tools`: ignored with a warning): `public_tools`, `private_read_tools`, `self_write_tools`, `write_tools`, `egress_tools` (required lists, empty allowed), `mcp_servers` (the knowledge servers: their MCP tools may be PUBLIC, and their caller token is withheld), `memory_mode` (`read-only` default, or `off`: nothing injected, nothing written), `pythia_ring_max` (`internal` default), `subagents` (false), `strip_context`, `disable_clarification`, `prompt`. A bad entry refuses the owner tier only.
  - **Relay**: tier `owner` runs `tier_agents.owner`, else the channel default (no per-message override); refused without a valid `tiers.owner` or when that agent (or the session's default) is not on the stack. Commands stay chat text. The probe lists `owner` in `tiers` under the same conditions.
  - **Run**: admission and the manager apply the policy last as for #174, minus the agent: `memory_mode` as the policy says (`read-only`: injected, never written; `off`: neither, the injector and MemoryMiddleware are not built), subagents and bootstrap off, `user_email` stripped. The tier is not stamped on the thread (a later web run there is the owner's own); a thread stamped `public` stays public (strictest wins: dm < owner < private < public).
  - **Assembly**: the agent's own tools minus `OWNER_TIER_EXCLUDED_TOOLS` (`task`, `batch_*`, `read_batch_result`, `invoke_acp_agent`, `update_agent`, `setup_agent`), no memory tools, the agent's skills, deferral as configured; memory injection only with `read-only`; Pythia retrieval clamped to `internal`. `guard_tier_middlewares` gives the guard a class for every bound and declared tool.
  - **Taint** (`TierToolGuardMiddleware`): classes decide what taints. WRITE (never taints) = named in `write_tools` or `self_write_tools`; PUBLIC (never taints) = named in `public_tools` and, for MCP, from a listed server URL (an in-process lookalike with a listed server's prefix is not public); PRIVATE (taints) = everything else, `private_read_tools`, MCP tools and unknown names included; injected memory is a PRIVATE read. A call is after taint when another call of the run, earlier or in the same model step, is PRIVATE (or memory was injected); the run boundary is the worker's pre-run message ids (else the last visible human message), so earlier turns do not count and the first PRIVATE call runs under the full ceiling. After taint only an allowlist runs: PUBLIC tools minus `egress_tools`, `private_read_tools` and `self_write_tools`. `self_write_tools` is a subset of `write_tools` by design (a Gmail draft is a write before taint and stays allowed after it, because it only writes to the owner's own account); a self-write missing from `write_tools` is logged. `egress_tools` beats everything; every other call (writes, egress, `bash`, browsers, sends, unknown tools) gets an error ToolMessage ("This turn read private data, so it can't write or search the web. Ask again in a new message to act."). `after_model`/`after_agent` stamp the run's AI messages with `argus_turn_private: [labels]` (the MCP server key, else the tool name's first word, or `memory`; header-safe, 32 characters, 16 labels at most).
  - **Signal**: the manager reads the stamps of the turn's AI messages into the outbound's metadata; the Slack adapter (relay transport only) posts that answer and every attachment of it (`present_files` output included) through a client carrying `X-Argus-Turn-Private: 1` and `X-Argus-Turn-Sources: <labels>`. The "Working on it" ack, reactions and ack cleanup use the plain client; the file bytes go to Slack's upload URL without them. Untainted turns send nothing new. Taint stays per turn: the router makes a thread's later posts drafts once it has seen the header, and a new turn may write again.
  - **MCP**: owner-tier calls send `X-Argus-Run-Tier: owner` to every server; the caller token is dropped only on the policy's `mcp_servers` (Pythia at the internal ring), so db/bq keep the owner's identity. All file access stays off the event loop (#174).
- Not done or simplified: private data an earlier tainted turn (or a web turn on the same thread) left in the history can reach a later untainted turn; the router's sticky drafts keep such answers out of the channel, but a later turn may write or search with it. `present_files` and `view_image` are PRIVATE unless listed: the first call taints the turn, and after another private read they are refused unless `private_read_tools` lists them. A PRIVATE call in the same model step as another PRIVATE call is after taint, so two unlisted PRIVATE calls in one step are both refused. `private_read_tools`, `self_write_tools` and `write_tools` match by name only; only PUBLIC MCP tools are bound to a URL.
- Why carry: the classes, the guard and the signal live in lead-agent assembly, the tool-call path and the Slack adapter's post, none of which has an overlay seam; the policy itself ships from acropolis in the image.
- Files: `backend/packages/harness/deerflow/agents/tier_policy.py`, `backend/packages/harness/deerflow/agents/middlewares/tier_tool_guard_middleware.py`, `backend/packages/harness/deerflow/mcp/run_tier.py`, `backend/app/channels/slack.py`, `backend/app/channels/manager.py`, `backend/packages/harness/deerflow/agents/lead_agent/agent.py`, `config.example.yaml`.
- Tests: `backend/tests/test_slack_owner_tier.py` (new, 48 cases: the owner entry's defaults, a bad entry refusing the owner tier only (each of the five lists required), ceiling keys ignored, memory off, ranking; classification with default deny for an unknown tool, a non-listed MCP tool, an aliased MCP tool and an in-process lookalike, infra tools PUBLIC when listed and `present_files`/`view_image` PRIVATE; the after-taint allowlist, a self-write that is also a write allowed after taint while a write-only tool is refused, egress beating `self_write_tools` and `private_read_tools`, the warning for a self-write missing from `write_tools`; labels and headers; the guard: everything in the ceiling before taint and the first PRIVATE call itself, after taint a private read, a self-write and a PUBLIC tool allowed while a write, egress also listed as PUBLIC, `bash`, a send, `present_files` and an unknown tool are refused, same-step PRIVATE siblings, an unknown tool tainting, earlier turns not counted with and without the worker boundary, injected memory, unbound tools refused, the stamp on a tainted answer only, the async path, the manager reading stamps; assembly keeping the owner's agent and tools minus subagents, update_agent and memory tools, memory off (no injector memory, no MemoryMiddleware, memory mode off at admission), the ring clamp in `build_middlewares`; admission with memory read-only and no memory write, no thread stamp, a public thread staying public; MCP: every server with `owner`, no caller token on pythia only, an untiered run unchanged; relay with and without `tier_agents.owner`, refusals, the probe listing owner; only the tainted answer and its file carrying the headers, and through the channel's own dispatch every post and upload of a tainted turn flagged and none of a clean one; an end-to-end owner run through a real manager and relay channel; a real LangGraph agent, sync and async, refusing the write after a calendar read and stamping the answer). `backend/tests/blocking_io/test_tier_policy_offloop.py`: owner admission, owner MCP calls, the probe and the guard plus flagged post under the strict gate. `backend/tests/test_slack_public_tier.py`: `owner` is restricted.
- Delete-when: with #174.
- Upstream status: none sent (Argus-specific).

---
- Sync 2026-12-12: the tainted-turn `upload_client` runs inside upstream #8854's rate-limited upload retry loop.

## Patch #176

**Patch #176 - Owner tier: INTERNAL company-data tools, and only calls that ran taint** (2026-11-18)

- Class: argus-additive on #175's `tier_policy.py` and `tier_tool_guard_middleware.py`. No upstream file changes.
- Intent: on 2026-11-18 a colleague's owner-mode Atlas was asked in a channel for the top Sentry error. Sentry was in no owner-tier list, so it was PRIVATE: the first Sentry call tainted the turn, the second was refused, and the answer became a draft. The next two turns failed outright, because a `sentry_issues` call the deferred-tool gate had rejected (it never ran) still counted as a private read, so the real call after `tool_search` was refused too. The refusal text spoke only of writes and web search, and the model invented a cause. Company data (errors, logs, code, analytics, GitHub) is internal, not private: the router only admits internal channels, so every reader is staff.
- Behavior:
  - **Policy** `tiers.owner` (both keys optional, so a policy from before #176 still parses): `internal_tools` (tool names) and `internal_servers` (server key -> http(s) URL; the only placeholder is a whole `{stack}` path segment, which matches one slug segment `[a-z][a-z0-9-]{0,62}`; any other brace refuses the owner tier).
  - **Classification**: INTERNAL = named in `internal_tools` and, for MCP, from a deployment server (global extensions config, never a personal one) whose URL matches `internal_servers`; an in-process lookalike carrying the prefix of a `mcp_servers` or `internal_servers` key is PRIVATE. PUBLIC MCP tools may now come from an internal server as well as from `mcp_servers`. WRITE is still checked first, so a write on an internal server stays a write, and an unlisted tool on an internal server stays PRIVATE.
  - **Taint**: INTERNAL never taints and is allowed after taint like PUBLIC (`NON_TAINTING_READ_KINDS`); `egress_tools` still beats it. `restricted_mcp_call_decision` is unchanged: the caller token is withheld only on `mcp_servers` (Pythia at the internal ring), so internal servers keep the owner's identity (the kb-api Sentry and Sumo suites refuse a call without one).
  - **Only calls that ran**: `run_private_sources` skips a tool call whose error ToolMessage the gateway wrote instead of running it: one the tier guard marked (`additional_kwargs.argus_tier_rejected`, set on every guard refusal) or the deferred-tool gate's exact text for that call's own name (`deferred_rejection_text`, pinned to `DeferredToolFilterMiddleware` by a test). A call still in flight (a same-step sibling) and a call a tool answered, error or not, still count.
  - **Refusal**: `taint_refusal(tool, sources)` renders `TAINT_REFUSAL` with the call's name and the turn's sorted private sources, says what a tainted turn may still use, and that a new message will run it as a draft.
- Not done or simplified: the deferred-tool gate's promotions still reset every run, so a model that remembers a tool from an earlier turn still spends one rejected call and a `tool_search` per turn (it no longer taints). `{stack}` is not bound to the gateway's own stack name: the URL comes from the stack's own deployment config, and atlas-mcp opens a project route only to that project's key, so it can reach only the stack's own route.
- Why carry: same as #175; the policy content ships from acropolis in the image.
- Files: `backend/packages/harness/deerflow/agents/tier_policy.py`, `backend/packages/harness/deerflow/agents/middlewares/tier_tool_guard_middleware.py`.
- Tests: `backend/tests/test_slack_owner_tier.py` (17 new cases: a policy without the new keys parses and keeps Sentry PRIVATE; the keys parse; seven bad entries refuse the owner tier only; classification of INTERNAL from a fixed and a `{stack}` URL, PUBLIC from an internal server, a write and unlisted tools on an internal server, a non-matching URL, a two-segment stack path, a personal server and in-process lookalikes; INTERNAL allowed after taint while egress wins; internal reads never tainting, an internal read after a private read, a write refused after a private read that followed an internal one; the 2026-11-18 turn replayed with Sentry PRIVATE running the real call after a deferred rejection; a marked guard refusal not tainting while a tool error, a deferred text under another name or without error status, and an in-flight sibling still count; the deferred text pinned to the gate; the refusal text; internal servers keeping the caller token while Pythia's is withheld). Existing assertions on the refusal now check the rendered text.
- Delete-when: with #175.
- Upstream status: none sent (Argus-specific).

---

## Patch #177

**Patch #177 - Slack thread context names its people** (2026-11-25)

- Class: argus-edit (backend: `app/channels/slack.py` `fetch_thread_context`, plus the helpers `_slack_person_name`, `_slack_person_label`, `_slack_name_mentions`). Amends #22 and #171.
- Intent: on 2026-11-25 an owner mentioned their Atlas under a colleague's channel post ("remind me next week"). The hydrated context named each author only as `<@U…>`, so the model invented a first name for the asker and wrote it into a reminder. The router already resolves names for `conversations.replies` in a channel (`user_name` per message, `people` for the mentions, names only); the adapter dropped both.
- Behavior:
  - A person's line reads `Name (<@U…>): text` when the router named them (the message's `user_name`, else the `people` map), `<@U…>: text` otherwise. A bot line prefers the router's `user_name` ("Atlas (Nicholas's)"), then #171's label; `is_author_bot` counts as a bot like `bot_id`.
  - A `<@U…>` or `<@U…|label>` mention inside a text gains the name the same way when `people` has it; an unknown id stays as it was.
  - Names are collapsed to one line, lose `<` and `>`, and are capped like a bot label, so a display name cannot forge a mention or close the context block. A non-dict `people`, a bad id or an empty name is ignored.
  - When any person in the block is still a bare mention, one closing line tells the model to refer to them by the mention and never by a guessed name. A fully named block is unchanged apart from the names.
- Not done or simplified: no `users.info` lookup from the adapter. The router names channel threads only, so an owner's DM thread and a direct (non-relay) Slack app such as Pythia's still show bare mentions, now with the no-guess line. The current message's own text is not rewritten.
- Why carry: the context block is built inside the adapter; there is no overlay seam.
- Files: `backend/app/channels/slack.py`.
- Tests: `backend/tests/test_channels.py` `TestSlackThreadContext` (4 new cases: authors and mentions named from `user_name` and `people`, a labelled mention, a named Atlas post, and an unknown id left bare with the note; a fully named thread without the note; an unnamed thread with it; a hostile or malformed name and a non-dict `people`).
- Delete-when: with #22.
- Upstream status: none sent (Argus-specific: the names come from the Argus router).

---

## Patch #178

**Patch #178 - Telegram approval cards for staged actions (the fork hook)** (2026-11-27)

- Class: argus-additive (backend: new `app/channels/_telegram_actions.py`; one call site each in `app/channels/manager.py`, `app/channels/_telegram_sender.py` and `app/channels/telegram.py`, 8 edited lines in upstream-shaped files).
- Intent: acropolis RFD 1741 (universal approval cards and a staged action queue). An Atlas agent stages an outside action (a GitHub comment, a calendar change, a Gmail send, an Asana change) with atlas-mcp's `action_stage`, and its owner approves or skips it. Slack and the web Inbox have their own surfaces; this is Telegram's: one tap on a card under the reply, also after an unattended run.
- Behavior:
  - `stamp_staged_actions`: on a Telegram reply, the ids of the `atlas_action_stage` answers of the current turn go into the outbound metadata under `argus_staged_actions`. Both final-reply paths (streaming, which Telegram uses, and non-streaming) are stamped, so a scheduled run's message carries them as a chat turn's does. Other channels are untouched.
  - `send_cards`: after the final reply is sent and the working emoji cleared, the overlay's `cards(ids, allowed_users, chat)` is asked for the cards, and each is sent as a message of its own, plain text (a payload is shown verbatim and never parsed as HTML), the buttons as an inline keyboard. One attempt per card. A streaming partial sends none.
  - `register`: the adapter adds one `CallbackQueryHandler` (`block=False`, since a press makes up to two calls to atlas-mcp and a webhook held that long is redelivered). `on_press` passes the update to the overlay's `on_callback(update, allowed_users)`, answers the callback query with its `answer` and, when it gives an `edit`, replaces the card's text with it, which also removes the buttons.
  - The overlay decides everything that matters for safety: cards and presses count only when the allowlist holds exactly one id, that id pressed and the chat is their private chat; a button carries an opaque id, never a token; once-only is atlas-mcp's claim.
  - The overlay is soft-imported at each seam. When it is missing, or raises, the reply is sent as before, no card follows, and a press is answered with no text; a handler that cannot be added never stops the channel from starting. The hook logs an exception's class only, never a payload, a token or an answer's text.
- Not done or simplified: an unattended run that stays silent (#31/#32: no real text and no file) sends no cards either, since they follow a reply; its actions wait in the web Inbox. A mirror message (#173) carries no cards. A card that fails to send is not retried. The callback query is answered after the decision, so a decision slower than Telegram's query lifetime shows on the card only.
- Why carry: an overlay alone cannot do it. Only the manager holds the turn's tool results, only the send path can put a message after the final reply, and a button press reaches code only through a handler on the adapter's application. The module that holds the logic stays in the overlay (acropolis `docker/deerflow-backend/argus_telegram_actions.py`), so this patch is the three seams and nothing else.
- Files: `backend/app/channels/_telegram_actions.py`, `backend/app/channels/manager.py`, `backend/app/channels/_telegram_sender.py`, `backend/app/channels/telegram.py`.
- Tests: `backend/tests/test_telegram_action_cards.py` (14 cases: a scheduled and a chat turn's final Telegram message carries this turn's ids and not an earlier turn's; nothing staged, or no overlay, leaves the reply as before; only Telegram is stamped and a raising overlay changes nothing; the cards follow the reply as plain messages with the buttons on the last part; no card for a partial, a reply without ids or a missing overlay; a failing overlay or card never breaks the reply; a press is handed over, answered and the card edited; a press nobody may act on leaves the card; a late answer still edits; one non-blocking handler is registered; the three call sites are present).
- Roll-out: the Telegram webhook must list `callback_query` in `allowed_updates` (acropolis `scripts/telegram-set-webhook.sh`, re-run once per Telegram stack), or presses never arrive.
- Delete-when: upstream gives channels a seam for after-reply messages and button callbacks that an extension can use, or the staged action queue is retired.
- Upstream status: none sent (Argus-specific: the queue is atlas-mcp's).

---

## Patch #179

**Patch #179 - A playbook fire may name the `event` run tier** (2026-11-28)

- Class: argus-edit (`PlaybookFireRequest`, `PlaybookFireResponse`, `_fire_tier`, `fire_playbook` and `_fire_into_web_chat` in `app/gateway/routers/playbooks.py`; `EVENT_TIER`, `POLICY_TIERS` and `_TIER_RANK` in `deerflow/agents/tier_policy.py`). Extends #30 and #174.
- Intent: acropolis RFD 1768 (company event bus), slice 9. Chronos wakes a person's Atlas when a bus event arrives for one of their subscriptions. The event's text is another citizen's app's data, so the run must get a tool ceiling the caller cannot widen. Before this patch the fire request had no `tier` field: pydantic dropped the key without an error, the route built the message's metadata from the schedule alone, and the channel manager binds a tier only from `metadata['argus_tier']`. A bus wake ran as the owner, with every tool, whatever Chronos sent (acropolis research ac-1891, steps 1 and 2).
- Behavior:
  - `PlaybookFireRequest.tier`: optional, and only `event`. Any other value is a 422. A channel tier (`public`, `private`, `owner`) is bound by the Slack relay from where a message was written, never by a caller.
  - A tiered fire puts the tier in `InboundMessage.metadata['argus_tier']` (the last key written, so no route key replaces it). #174's machinery does the rest unchanged: the manager applies the policy last, run admission applies it again and binds it to the thread, the tool filter holds the ceiling, and every MCP call carries `X-Argus-Run-Tier: event`. In a web chat (`fresh`) the tier rides the run context to the same admission.
  - The policy decides the agent and the memory mode. The fire's `agent`, `memory` and `allowed_tools` do not count, and `PlaybookFireResponse` names the agent and memory that run.
  - `PlaybookFireResponse.tier` echoes the bound tier. A gateway before this patch has no such field, so a caller that sent a tier and reads none back knows the run was not restricted.
  - Refused at the route, where the caller gets the reason, and not later in the async turn: 409 when the image has no valid `tiers.event` policy or the policy's agent is not on the stack (as the relay refuses, #174); 422 on an IM channel without a `topic_id`, and 422 in an existing web chat (`thread_id`). Admission binds a tier to the thread it runs on, so either would restrict the person's own chat for every later run.
  - `event` joins `POLICY_TIERS` with the public shape (`agent` and `tools` required, memory never read, no subagents) and ranks above the owner tier and below `private` and `public`: a later untiered or owner run on a thread an event run stamped stays at the event ceiling, and a channel's own thread keeps the channel's audience rule.
- Not done: the policy itself (`tiers.event` in acropolis `docker/deerflow-backend/argus-tier-policy.json`, with an agent that exists on every stack) and the caller (Chronos `wake.fire_intent` sending `tier: event` on a topic of its own for bus wakes) are acropolis's, in slice 9. Until both ship, nothing sends the field and every fire is as before. The Slack relay does not learn the tier: it refuses a tier with no `tier_agents` entry, as before.
- Why carry: the route and the tier table are fork code (#30, #174); upstream has neither.
- Files: `backend/app/gateway/routers/playbooks.py`, `backend/packages/harness/deerflow/agents/tier_policy.py`.
- Tests: `backend/tests/test_playbook_fire_tier.py` (18 cases: an event fire runs the policy's agent with memory off and the answer names them; an untiered fire is as before; only `event` may be asked for; no topic, an existing web chat, no policy, a refused policy entry and a missing agent are each refused with nothing published; a Slack delivery keeps its conversation kind beside the run tier; a fresh web chat carries the tier in its run context; the manager binds the fired tier and the policy wins over the citizen's session; admission stamps the topic's thread and a later untiered run there stays at the ceiling; the tier's rank; the policy's shape).
- Roll-out: none by itself. The acropolis pin bump that carries this patch is slice 9's, with a fleet gateway rebuild.
- Delete-when: bus-caused wakes stop going through the playbook fire route, or #174 is retired.
- Upstream status: none sent (Argus-specific: the tier policy is the overlay's).

## Patch #180

**Patch #180 - SQLite bootstrap is serialised across processes** (2026-11-28)

- Class: argus-edit (`_sqlite_lock` in `deerflow/persistence/bootstrap.py`; new `_sqlite_file_lock`, `_sqlite_file_lock_path`, `_SQLITE_FILE_LOCK_POLL_SECONDS`).
- Intent: pythia and pyrrhus keep their app database in SQLite and run two uvicorn workers. At the 2026-11-28 promote both of pythia's workers read revision 0058 and upgraded to 0064 at once: one died on `table coord_task_grants already exists`, uvicorn respawned it and it found head. Upstream treats multi-process SQLite as best-effort (file lock, 30 s `busy_timeout`, idempotent revisions), which does not cover two `op.create_table` calls, so every migration that adds a table repeats the crash on those two stacks.
- Behavior:
  - After the per-engine `asyncio.Lock`, `_sqlite_lock` takes an exclusive `flock` on `<db>.bootstrap.lock` in the database's directory and holds it until the bootstrap body finishes, including the alembic worker thread (`await_drained`), so a second process reads the revision only after the first has written head.
  - A separate lock file, not the database: alembic's own connections never wait on it, which is the deadlock that rules out `BEGIN IMMEDIATE` on the database.
  - Acquisition polls `LOCK_NB` every 0.2 s with `asyncio.sleep` and waits as long as the holder takes, as the Postgres advisory lock does. A cancelled waiter closes its descriptor and holds nothing. The kernel releases the lock when its holder dies, so a crashed worker cannot leave it stuck.
  - In-memory databases (`:memory:`, empty path), URI-form paths (`file:`) and platforms without `fcntl` keep the in-process lock alone, as before.
- Why carry: upstream chose not to add an OS file lock for a deployment shape it discourages (`_sqlite_lock` docstring). Ours runs it on two stacks.
- Files: `backend/packages/harness/deerflow/persistence/bootstrap.py`.
- Tests: `backend/tests/test_persistence_bootstrap_sqlite_file_lock.py` (6 cases: the lock file sits beside a file database and is absent for in-memory ones; a bootstrap waits while another holder has the lock and finishes at head after release; a cancelled waiter leaves the lock free; two worker processes upgrading one file from `0001_baseline` both exit 0 at head. Without the lock that last case fails every run, one worker dying with alembic `CommandError` on `alembic_version`).
- Roll-out: rides the next acropolis pin bump; matters at the next migration on pythia or pyrrhus.
- Delete-when: pythia and pyrrhus move their app database to Postgres or run one worker, or upstream serialises SQLite bootstrap across processes.
- Upstream status: none sent (upstream declined the file lock by design; offer it if they ask).

## Patch #181

**Patch #181 - The thread-directory upgrade leaves in-volume thread links in place** (2026-12-12)

- Class: argus-edit (`deerflow/persistence/thread_meta/directory_upgrade.py`: new `_in_volume_alias`; an `alias_root` argument on `_thread_directories`, `classify_thread_directories` and `_upgrade_thread_bucket`, passed by `upgrade_user_thread_root`).
- Intent: upstream #8829 (in the 2026-12-12 sync) runs a one-time upgrade of every `users/<id>/threads/` bucket at gateway startup and raises on any symlinked thread directory ("Cannot migrate linked thread storage"). Acropolis's `scripts/atlas-telegram-owner-migrate.py` (2026-10-11) moved each stack's Telegram threads into the owner's web bucket and left a relative link `users/<telegram id>/threads/<tid> -> ../../<owner>/threads/<tid>` at every old path, so `/f/` links already sent in Telegram (#102) keep opening. 19 of 22 stacks hold 3 to 13 such links, so on the 2026-12-12 canary the atlas-nicholas gateway exited at startup after moving 32 directories into `.attachment-recovery` (rolled back by hand).
- Behavior:
  - A thread entry that is a link (or junction) whose target resolves inside the data root, existing or not, is skipped: not migrated, not renamed, not quarantined, and not counted as a spelling of its thread, so a thread recorded under the link's bucket with no real directory there is accounted for instead of flagged ambiguous.
  - The files live at the link's target, which the same upgrade reaches in that bucket. Lowercase thread IDs keep their directory name (`thread_directory_name`), so a link stays valid after the upgrade.
  - Unchanged from upstream: a link leaving the volume raises; a linked `threads` bucket or user directory raises; a directory the upgrade cannot attribute to its bucket's owner is still preserved under `.attachment-recovery`. At the 2026-12-12 promote that was 0 to 2 per Atlas stack, 34 on atlas-nicholas and 21 on pythia. On the Atlas stacks they are deleted threads or old copies of live threads in the pre-isolation `default` bucket, which the chat never read. On pythia they are spilled `knowledge`/`kb_query` results that Slack threads wrote under the Slack user's bucket while their rows say `default`. 29 folders of live threads held the only copy of their files (8 on Atlas stacks, 21 on pythia), reachable only by a legacy two-segment `/f/` link or a re-read of an old spill; `scripts/migrate_user_isolation.py` classifies without an `alias_root` and still refuses every link.
- Why carry: the links are Argus data from an Argus migration; upstream has no reason to accept links it did not create.
- Files: `backend/packages/harness/deerflow/persistence/thread_meta/directory_upgrade.py`.
- Tests: `backend/tests/test_thread_directory_upgrade_links.py` (7 cases: a Telegram owner-migration link is left in place and still serves its file with no recovery folder; a link beside a thread its bucket owns quarantines nothing when the link's thread is also recorded there; a dangling in-volume link is skipped; an unrecorded directory is still preserved for recovery; a link out of the volume and a linked bucket still refuse and leave no marker; classification without an alias root still refuses. The first four fail without the patch). Also checked against a copy of the folder layout and thread rows of all 22 stacks: every upgrade completes and every link that resolved before still resolves.
- Roll-out: rides the next acropolis pin bump. The upgrade runs once per data volume, at that stack's first start on the new image.
- Delete-when: the Telegram compat links are removed from every stack (they only serve `/f/` links minted before 2026-10-11), or upstream's upgrade accepts in-volume links.
- Upstream status: none sent (Argus data shape).

---

## Patch #182

**Patch #182 - Saved tool outputs stay readable by the mounted sandbox** (2026-12-21)

- Class: argus-edit (`deerflow/agents/middlewares/tool_output_budget_middleware.py`: `_StorageDir.open_private` creates with `0o644`).
- Intent: upstream #9401 (in the 2026-12-20 sync) creates every saved tool output, on first publication and on blob recovery, with a fixed `0o600`. On Argus the gateway owns thread storage (root in its rootless container) while the per-thread AIO sandbox mounts `/mnt/user-data/outputs` and runs its shell server as `gem` (uid 1000), so every agent `python3`, `cat` or `grep` on a saved output failed with "Permission denied". Found at the 145d7d4e canary (2026-12-21) before any stack hit it; in the 14 days before, Atlas agents opened a saved output from the shell about 1,640 times (mostly `python3` parsing JSON). `read_file` was never affected: #166 reads the gateway's own copy.
- Behavior:
  - Saved outputs and their `.tool-output-*.tmp` staging files are created `0o644` narrowed by the umask: the owner reads and writes, others only read (`0o644` under the usual `022`, `0o600` under `077`). Never group- or world-writable, whatever the umask.
  - Unchanged from upstream: exclusive creation of a unique staging file, the mode set at creation before the first byte, atomic replacement, the directory-descriptor and path fallbacks, and digest-matching restores reused without changing their mode.
- Why carry: upstream's documented alternative is to run every gateway as the sandbox reader's UID, which on Argus changes the user each gateway runs as and its access to thread storage, config and the socket proxy. Before #9401 the files were `0o644` under the gateway's umask, so this restores last week's exposure and nothing wider.
- Files: `backend/packages/harness/deerflow/agents/middlewares/tool_output_budget_middleware.py`, `backend/packages/harness/deerflow/agents/middlewares/TOOL_OUTPUT_PERSISTENCE.md`.
- Tests: upstream's `test_published_output_is_owner_only` (`backend/tests/test_externalize_failure_cleanup.py`) and `test_blob_restore_keeps_outputs_owner_only` (`backend/tests/test_tool_output_restore_permissions.py`) now expect `0o644 & ~umask` for first publication, replacement through both openers, and sync and async blob restore, under umasks 000, 022, 002 and 077. Both fail without the patch.
- Roll-out: rides the next acropolis pin bump. Files saved while 145d7d4e ran (the atlas-nicholas canary from 2026-12-20 18:24 CET) keep `0o600` until rewritten; fix those by hand.
- Delete-when: the gateways write thread storage as the sandbox's UID, or upstream makes the mode configurable.
- Upstream status: none sent (a deployment choice upstream documented).

---

## Dropped / deferred / re-expressed (v2.0.0 rebase record - do not re-add blindly)

**Dropped at the 2026-12-29 upstream sync (base `44c5c96d2` -> `4f63a1bd0`):**

- **#61 WebUI `recursion_limit` 10000**: upstream's web client sends no step
  limit any more and the lead agent's budget counts model turns.

**Dropped at the 2026-12-20 upstream sync (base `04f741060` -> `44c5c96d2`):**

- **#72's batch `str_replace` (`replacements`)**: upstream #9190's `edits`
  validates every edit before one write and guards each against the elision
  placeholder. Ordered edits with a per-entry `replace_all` remain in #73's
  `workspace_patch`.
- **#130's own hint-name list**: upstream #9327's `SYNTHETIC_HINT_MESSAGE_NAMES`;
  the fork only adds three names to it.

**Dropped at the 2026-11-21 upstream sync (base `66f00e7b8` -> `1c286b933`):**

- **#92 per-subagent `thinking_enabled`**: upstream #7668 carries it, with
  `reasoning_effort`, on every kind of subagent definition.
- **#94 frequency warning as a checkpoint** and **#100 fresh-result
  extension**: upstream #8248 made the per-tool frequency layer a metric that
  never warns or stops. The same change removed the loop halves of #82 and #83
  and the volume-cap half of #68.
- **#153 shell results graded by exit code**: upstream #7986 and #8396 grade
  by exit status and removed classification by words.
- **#162's client-side message queue**: upstream #7729 Queue and Steer. The
  tab-title marker stays under #162.

**Dropped at the 2026-10-25 upstream sync (base `65a18618` -> `66f00e7b8`):**

- **#58 runtime honouring of the agent-source policy**: upstream #6935 deleted
  skill tool enforcement (`skills/tool_policy.py`, `SkillToolPolicyMiddleware`),
  so there is no skill filter left to switch off. #53's ceiling and #43's
  schedule list live on in the fork-owned `tools/agent_tool_policy.py`.
- **#124 sandbox prewarm (reclaim a known sandbox)**: decision d1, upstream
  #6998's `sandbox.prewarm` (speculative acquire for a thread without a
  sandbox) replaces it under the same key.
- **#132 prewarm for playbook fires**: decision d1, with #124;
  `sandbox.prewarm_playbook_runs` loads as an ignored extra until
  atlas-template drops it.
- **#93's MCP catalog half** (periodic schema refresh, last-good retention of
  failed servers): decision d3, upstream #6734/#6795 per-server discovery. The
  receipt half stays as #93.
- **#47 per-lead-model summarization overrides**: decision d8, upstream config
  (`summarization.model_name: null`, a fraction trigger, per-model
  `context_window`); `per_model` is accepted and ignored with a warning.
- **#143 cause-aware blocking** (`tool_progress.cause_aware_blocking`,
  `dispatcher_tools`): decision d6, enabled on 0 of 22 stacks. Removed with
  `regrade_tool_meta`, the per-function dispatcher state and the `invalid_args`
  grade; #153's exit-code table and `command_failed` hint stay, its
  `exit_code` meta key (only #143 read it) went.
- **#144 allowlisted runs read their own offloads**
  (`tool_output.read_offloads_in_allowlisted_runs`,
  `offload_reader_middleware.py`): decision d6, enabled on 0 of 22 stacks.
- **#145 skill auto-routing guards** (`skills.auto_route_unattended`,
  `auto_route_guard`, `reread_only_after_summary`): decision d6, set on 0 of 22
  stacks. `skill_context.py` is upstream's again; #147 and #155 in
  `durable_context_middleware.py` and `tool_error_handling_middleware.py` are
  unchanged.
- **#146 `tool_search.answer_bound_directly`**: decision d6, set on 0 of 22
  stacks. #57's no-match reply for a directly bound tool stays.
- **#4 `AsyncPostgresSaver.aprune`** (`runtime/checkpointer/_postgres_aprune.py`
  and its import hook in `async_provider.py`): decision d5, nothing called it
  (`make prune-threads` is SQL in acropolis `scripts/prune-threads.sh`). The
  langgraph PR draft in acropolis `docs/upstream-drafts/` can still go on its
  own.
- **#5 per-event-loop httpx client**: decision d5, ledger only. The code was
  lost at the 2026-08-15 sync (`models/factory.py` equals upstream) and no
  "Event loop is closed" was logged since; re-port only if it returns.
- **#7/#18 ArgusTodoMiddleware and #41 stringified `write_todos` coercion**:
  decision d5, the planner skill they deferred to left the fleet on
  2026-08-19. Plan mode uses upstream's `TodoMiddleware` for every agent;
  `AgentConfig.uses_planner_pipeline` is accepted and ignored (one WARNING per
  process) because glm-planner on pythia, pyrrhus and `projects/_template`
  sets it.
- **#42 subtask `isLastGroup`**: ledger only, it never landed (#67 superseded
  it).
- **#54 PatchedChatQwen** (`models/patched_qwen.py`): decision d5, no stack
  configures it. Upstream's `PatchedChatMiMo` is the pattern if
  `preserve_thinking` on local-qwen comes back.
- **#73's adaptive reasoning** (`adaptive_reasoning`): decision d5; the rest of
  #73 stays (see its section).
- **#91 graceful run stream options**: upstream #5159 (in the base since the
  2026-09-11 sync): the frontend strips `streamResumable` and forces the chat
  stream modes, and `RunCreateRequest.stream_resumable` accepts the SDK's
  `false`. `run_models.py`, `runtime/stream_modes.py`, `core/api/stream-mode.ts`
  and their tests are upstream's; a client that sends `stream_resumable: true`
  or an unsupported mode gets a 422 again (no Argus caller does: atlas-mcp and
  Aeacus use `runs/wait`, the channel manager streams `messages-tuple` and
  `values`). #59's sanitizer test (`onDisconnect` kept) stays.
- **#35 landing-galaxy CPU/GPU cut**: upstream #4622 (`useRenderActivity`
  unmounts the galaxy when hidden, off screen or under reduced motion).
  `galaxy.jsx` and `landing/hero.tsx` are upstream's; only non-Atlas stacks
  show that page.
- **#79 Agents navigation and no in-UI creation**: folded into #110 (the
  redirect and the gallery copy); the navigation part is upstream's block.
- Thinned in the merge (sections kept): #37's empty-final retry (upstream
  #5080), #44's httpx pin (upstream `UrlRedactionFilter`), #53's subagent half
  and the `tool_policy.source` switch, #57's prompt guidance (upstream #6935),
  #65's chat UI half (decision d9) with the unledgered empty context-badge hide
  (c6851f981) and the unledgered browser-panel removal (408b037d5), #89's
  brand-mark test ids, #97's 4-most-recent cap and reducer edit (upstream
  #6828/#6829), #153's exit parser (upstream #7271).

**Dropped at the 2026-10-10 upstream sync (base `fc26204d` -> `65a18618`):**

- **#96 journal order of short-circuited tool results**: upstream #5671.
- **#87 background MCP refresh, and #86's MCP half**: upstream's MCP-only config comparison.
- **#73's uncontended-lock shortcut**: upstream #6511.

**Dropped at the 2026-09-23 upstream sync (base `3f0b6ecc` -> `fc26204d`):**

- **#3 read_file loop-detection bucket**: upstream #5578 (exact line window).
  Config key kept as a deprecated no-op until atlas-template drops it.
- **#78 profile/runtime kwarg merge**: upstream #5403. Precedence note in the
  #78 section.
- **#67 frontend rejoin hook** (`active-run-rejoin.ts`): upstream #5536. The
  `owningRunIsActive` fallback stays under #67.
- **Settings > Tools page** (`tool-settings-page.tsx`, fork commit 5312b012,
  numbered #165 at the 2026-10-25 sync): upstream #5468 moved tool management into the
  Capability Center and deleted the page. The read-only system-tools list now
  renders under the plugin gallery from the fork-owned
  `capabilities/system-tools-list.tsx`; `/api/mcp/system-tools` and
  `useSystemTools` are unchanged.

**Dropped at the 2026-09-11 upstream sync (base `3a967d4f` -> `3f0b6ecc`):**

- **#63 Summarization must not resurrect answered user turns**: a verbatim
  backport of upstream `0a3c04eb` (#4882), which is now in the base.
  `_prepare_compaction`/`_preserve_dynamic_context_reminders` merged
  byte-identical and the four tests exist in upstream's suite and pass.
- **#80 Sandbox hardening knobs** (`SandboxConfig.memory/pids_limit/cpus/
  cap_drop/cap_add/seccomp_profile/no_new_privileges/extra_run_args`):
  retired into upstream's own hardening (`9e2c1be6` #4986, `83cb6767` #5163,
  `0f7d8709` #5152). Upstream now starts every sandbox with `--cap-drop=ALL`
  plus CHOWN/FOWNER/SETUID/SETGID/DAC_OVERRIDE, `no-new-privileges`, memory
  2g / cpus 2 / pids 512 defaults, and reads `DEER_FLOW_SANDBOX_MEMORY`,
  `_CPUS`, `_PIDS_LIMIT`, `_SECCOMP_UNCONFINED=0` (sends `seccomp=builtin`),
  `_SECCOMP_PROFILE`, `_IMAGE_STARTUP_CAPS`, `_CONTAINER_USER`, `_NETWORK`.
  The config keys are inert now (`SandboxConfig` allows extra fields) and stay
  in the stack configs because the Argus socket proxy reads `sandbox.memory/
  pids_limit/cpus` as its policy input. The Argus stage A profile (3 GB, 1024
  pids, 8 CPUs, no-new-privileges, the runtime's default seccomp filter)
  therefore lives in the gateway environment plus the socket proxy: measured
  on this host 2026-09-11 with the pinned image, upstream's capability set
  starts and is ready in 4 s (effective caps exactly the five), a bare
  `--cap-drop=ALL` does not start, Podman 5.8 rejects `seccomp=builtin`, and
  Docker CLI 29 inlines a `seccomp=<path>` profile which Podman's compat API
  rejects, so the proxy must map `seccomp=builtin` to the host's default
  profile and allow exactly that capability set under `CapDrop: ALL`. That
  rollout order is recorded in acropolis `docs/DEERFLOW-SYNC.md`.
- **#67, backend half** (`cancel_on_disconnect` tristate on the join/stream
  endpoints): subsumed by upstream `bf740ffa` (#5041), every join surface
  passes `apply_on_disconnect=False`. Frontend half kept.
- **Dead code removed while re-applying**: `SubagentExecutor._load_skill_messages`
  (re-added by the 2026-08-15 rebase, never called), loop detection's
  `_bash_subcategory` (superseded by `_bash_classify`), `threads.py`'s
  duplicate `_CONTAINER_SANDBOX_ID_RE` block and `_is_pin_metadata_patch`,
  the #20 `legacy_base64` checkpoint fallback, and #72's `CHANGELOG.md` entry.

**Dropped as upstream-subsumed (verified during the 2026-06-29/30 rebase):**

- **#8 `langgraph_auth` lazy-init** (numbered #9 in the pre-v2 PATCHES.md):
  dead since Argus moved off standalone `langgraph dev` to the gateway
  runtime; the fork had already self-dropped it 2026-06-03. Do not revive
  unless we run `langgraph dev` standalone again.
- **#17 agent-dir-fallback** (shared-dir fallback when the per-user dir has
  only `memory.json`): upstream fixed it better (upstream issue #3390).
- **`supports_streaming` override**: now native upstream. **CORRECTION
  2026-07-01: this override is NOT patch #10.** The rebase note originally
  recorded "#10 supports_streaming override, dropped" - a mislabel that
  silently regressed Telegram artifact delivery until 762b61eb re-wired the
  presenter. Patch #10 (the Telegram artifact presenter) is alive; see its
  section. Do not treat #10 as obsolete on the next sync.
- **3 pre-2026 loop-detector patches** (nudge-toward-observation,
  edit-aware-reset, layer-2 frequency drop): subsumed by upstream's
  warning-queue architecture back in the 2026-05-28 upgrade; if Qwen loop
  behavior regresses, re-tune against the current architecture.

**Deferred (do not port as-was):**

- **#27 agent sub-component pooling** (perf-only half of the old #27; the
  fire-and-forget emoji half lives on in the telegram chain): its cache key
  cannot capture v2.0.0's deferred-tools subsystem inputs, so porting it
  risks stale prompts for zero behavior change. If the perf matters,
  re-derive against the `assemble_deferred_tools` /
  `build_middlewares(deferred_setup=...)` shape.

**Re-expressed as config fields (no longer constant patches):** see #2 and #3.

**Not carried - verify on next sync (suspected silent drops, like #10 was):**

- **#19 agent-chat model precedence** (3 pre-v2 frontend commits: per-thread
  override, else the agent's pinned model, no global last-pick bleed): absent
  from `v2.0.0..2df36c99` and NOT visibly upstream-subsumed - at tip, the
  agent chat page still injects only `agent_name`
  (`frontend/src/app/workspace/agents/[agent_name]/chats/[thread_id]/page.tsx`,
  `context: { ...settings.context, agent_name }`) and InputBox still gates
  modes on `supports_thinking` via `context.model_name`. If glm-planner mode
  gating is broken again in the UI, re-port as a new numbered patch.
- **#12 sandbox Created-but-not-Running detection**: absent from the carry;
  upstream v2.0.0 ships sandbox orphan reconciliation and #33's network mode
  removes the port-bind root cause. Presumed subsumed; confirm if sandboxes
  ever hang in Created again.

---

## Carry budget ledger

Re-measure at every sync (`git diff --shortstat <upstream-base>..argus` plus
the upstream-file edit split). The goal is that these numbers go DOWN over
time as patches are upstreamed or subsumed; a rising channels number means the
telegram subsystem needs the FORK-REVIEW lever-1 treatment (upstream the
design or move it behind an extension point).

| Date | Base | Commits | Files | Lines | Upstream-file edited lines |
|---|---|---|---|---|---|
| 2026-07-01 | v2.0.0 -> 2df36c99 | 29 | 85 | +6168 / -812 | ~1600 (~1460 in `app/channels/`) |
| 2026-07-02 | v2.0.0 -> #40 tip | 32 | 90 | +7433 / -668 | app-code excl. tests/docs: 1923 (776 in `app/channels/`, was 1099); tests: 1350. #40 cut `telegram.py` 574 -> 251 |
| 2026-09-02 | bytedance/main 3a967d4f (2026-08-15) -> c58d6168 (#79) | 140 | 240 | +17512 / -1740 | app-code excl. tests/docs: 5957 (802 in `app/channels/`); tests: 3389. Measured against the merge-base with `bytedance/main` (v2.0.0 sits on `2.0.x-dev`, not `main`); over the 2,500 alarm, see acropolis docs/DEERFLOW-SYNC.md |
| 2026-09-08 | bytedance/main 3a967d4f (2026-08-15) -> 00c5cd72 (#89 follow-up) | 131 | 288 | +24023 / -2022 | app-code excl. tests/docs: 7147 (802 in `app/channels/`); tests: 4585. Base 24 days old and upstream 211 commits past it: all three Cerberus `fork_drift` warnings tripping. 2.9x the 2,500 alarm; the sync is the next action, see acropolis docs/DEERFLOW-SYNC.md |
| 2026-09-11 | bytedance/main 3f0b6ecc (2026-09-11) -> sync/upstream-20260911 | 169 + merge | 289 | +23857 / -1802 | app-code excl. tests/docs: **6,974** (872 in `app/channels/`); tests: 4,358. The sync moved the base 237 commits and retired #63, #80 and #67's backend half, but carry fell only 173 lines (7,147 -> 6,974): the retirements are offset by re-expressing #68/#69 onto upstream's larger middleware and by `app/channels/` growing 802 -> 872. Still 2.8x the 2,500 alarm, so the levers that matter next are upstreaming (#84, #68/#69, #66, #67, #78 and the two staged drafts) and `prompt.py`'s 350 lines (D-C3), not another sync |
| 2026-09-23 | bytedance/main fc26204d (2026-09-23) -> sync/upstream-20260923 | 143 + merge | 299 | +24503 / -1821 | app-code excl. tests/docs: **7,242** (880 in `app/channels/`); tests: 4,516. Up 268 from 6,974 although #3, #78 and #67's rejoin retired: the 09-11..09-23 carry (#93 operation receipts, the extension api bump) landed in between, and re-expressing onto upstream's larger designs (interaction policy, artifact classifier, gate lock) costs lines. The base is 0 days old. Still 2.9x the 2,500 alarm; the levers are unchanged (upstream #84, #68/#69, #66, #67's fallback, prompt.py) |
| 2026-10-10 | bytedance/main 65a18618 (2026-10-10) -> sync/upstream-20261010 | 209 + merge | 329 | +26435 / -1884 | app-code excl. tests/docs: **7,515** (905 in `app/channels/`); tests: 5,276. Down 29 from the pin's 7,544 although #105 was added: #96, #87 and #86's MCP half retired, while re-expressing #20/#97, #49 and #93 onto upstream's larger designs costs lines back. 537 upstream commits in 17 days (about 32 a day); still 3.0x the 2,500 alarm. Levers unchanged (upstream #84, #68/#69, #66, #67's fallback, prompt.py) |
| 2026-10-25 | bytedance/main 66f00e7b8 (2026-10-25) -> sync/upstream-20261025 (206defc45) | 230 + merges | 457 | +40549 / -2513 | app-code excl. tests/docs: **10,961** (1,518 in `app/channels/`); tests: 7,342. Down 969 from the pin's 11,930 (29daaca04 on base 65a18618) although the merge added #160-#165 (mostly ledgering carry that already existed): retired #58, #124, #132, #47, #93's catalog half, #91, #35; thinned #37, #57, #61, #65's UI half, #89, #97, #153; dropped #143-#146 (d6) and #4, #54, #7/#18, #41, #73's adaptive reasoning (d5). Most of the d5/d6 code lived in fork-only files, which this column does not count. `app/channels/` grew 137 lines: #150, #128, #45 and the coalescer re-expressed onto upstream #7104's admission and idempotency, and #6791 ported into `_telegram_sender.py`. Tests fell from 49,841 because `backend/.test_durations` is upstream's again. 472 upstream commits in 15 days; still 4.4x the 2,500 alarm |
| 2026-12-12 | bytedance/main 04f741060 (2026-12-12) -> sync/upstream-20261212 | 405 incl. merges | 496 | +49207 / -2420 | app-code excl. tests/docs: **11,801** (2,093 in `app/channels/`); tests: 7,283. Down 19 from the pre-sync pin's 11,820 (586ef150c on base 579b12bbe): #125's durable-context half, #147's layout half and #89's header room retire, while the re-expressions and the four fixes to auto-merged code (#72, #73, #154, #156) add most of it back. 14 days since the last sync against a weekly cadence: 203 commits, 32 conflicted files. The 2026-11-21 and 2026-11-28 rows are in acropolis docs/DEERFLOW-SYNC.md |
| 2026-12-20 | bytedance/main 44c5c96d2 (2026-12-20) -> sync/upstream-20261220 (2c70b8d81) | 412 incl. merges | 503 | +49311 / -2409 | app-code excl. tests/docs: **11,742** (2,093 in `app/channels/`); tests: 7,311. Down 109 from the pre-sync pin's 11,851 (804de9ee): #72's batch `str_replace` and #130's hint list retire onto upstream #9190 and #9327, #67's subtask fallback thins onto #9494, and the sidebar patches' edits to upstream files fall from 129 to 104 lines on upstream #8315's registry (their entries moved to the fork-only `argus-nav-items.ts`, 82 lines this column does not count). Eight days, 156 commits, 20 conflicted files (51 hunks); `app/channels/` unchanged |
| 2026-12-29 | bytedance/main 4f63a1bd0 (2026-12-29) -> sync/upstream-20261229 | 417 + merge | 508 | +49682 / -2479 | app-code excl. tests/docs: **11,855** (2,118 in `app/channels/`); tests: 7,574. Up 105 from the pre-sync pin's 11,750 (0e24fa96): #61 retires, but #68's cover for upstream's stagnation layer, #82's own hint source, #109 on agent definitions and #40's port of #9602 and #9633 cost more than it gives back. Nine days, 266 commits, 34 conflicted files |

Methodology note (2026-07-02): the last column is now measured against the
`v2.0.0` tag over files that exist at v2.0.0 (insertions+deletions), split
app-code vs tests. The 2026-07-01 row's ~1600/~1460 came from FORK-REVIEW's
2026-06-30 measurement against merge-base 2ace78d1 with a different file
scope and is not directly comparable; like-for-like against v2.0.0 the
pre-#40 tip was 2246 app-code (1099 in `app/channels/`). Reproduce with:
`git diff --numstat v2.0.0 | while read a d f; do git cat-file -e
"v2.0.0:$f" 2>/dev/null && echo "$a $d $f"; done | awk '...'`.

- Numbering: opened 2026-08-27 as #69, while the ledger backfill of 2026-09-02 assigned
  #69 to the loop-detection near-duplicate downgrade; renumbered to #84 when merged
  on 2026-09-04 (security wave 2, S-2.6).

## Patch #96

**Patch #96 - Short-circuited tool results journaled in order** (2026-09-25)

- Class: argus-edit (`deerflow/runtime/journal.py`, `RunJournal.on_chat_model_start`).
- Intent: a tool result a middleware answers itself (a ReadBeforeWrite block, an ask_clarification) never fires `on_tool_end`. Upstream #4666 persists those in `_reconcile_final_tool_messages`, but only at `on_chain_end`, so they got `seq` numbers after the final answer and the thread feed rendered recovered blocks as errors below the reply (atlas-nicholas thread f6fbf21f, three `str_replace blocked` rows under "Done, all three"). The result is already in the next lead-agent model input, so `on_chat_model_start` now persists unrecorded current-run tool results there, using the same `_should_reconcile_tool_message` predicate. `_put` commits the pending AI response first, so the order is call, result, next response. The chain-end reconcile stays as the backstop; identity dedupe keeps it at one row. Subagent and middleware model calls are skipped.
- Tests: `TestShortCircuitedToolResultOrder` in `backend/tests/test_run_journal.py`.
- Delete-when: upstream journals middleware-returned ToolMessages at the point they are produced.
- Upstream status: candidate for an upstream PR (a small, general ordering fix to #4666).
- Sync 2026-10-10: RETIRED. Upstream #5671 (3d5cc1ef) persists middleware-answered tool results at the next lead-agent model start, for the results after the latest tool call; `runtime/journal.py` is upstream's file and our `TestShortCircuitedToolResultOrder` passes on it.

## Patch #97

**Patch #97 - view_image: fit the many-image limits** (2026-09-28, tightened 2026-09-30)

- Class: argus-edit (`view_image_middleware.py`, two helpers and three call-site lines; until 2026-10-25 also `merge_viewed_images` in `thread_state.py`); generic-upstreamable.
- Intent: `ViewImageMiddleware` re-sends every image the thread has ever viewed on each `view_image` call, and Anthropic rejects a request carrying more than 20 images when any is over 2000 px on a side (Bedrock 2000, Vertex 2576). A visual-review thread crossed 20 and then failed with a 400 on every later view (atlas-nicholas thread 0e223809, 22 viewed images, seven 1600x2036..2239 screenshots and a 1600x3648 infographic). Now each injected image is downscaled so its long edge is at most 2000 px (opaque results as JPEG q85, because resampling defeats PNG compression; transparent ones stay PNG), and the description line gives the original size. Only the 20 most recent viewed images are re-sent, with a line saying how many earlier ones were left out. The reducer moves a re-viewed image to the end, so dict order is view recency. Size and SHA-256 checks still run on the original bytes, before the downscale. The patch #20 describe path gets the same cap and downscale. Replayed on the failing thread's images through LiteLLM: unpatched 400, patched accepted, payload 8.3 MB to 4.4 MB. **Tightened 2026-09-30** to 4 images at a 1568 px long edge (Anthropic's recommended edge): atlas-nicholas thread 60e3181f re-sent 24 screenshots (35 MP, ~37k vision tokens) on local-qwen, whose SGLang image preprocessing (PIL backend, CPU) outlived the 600 s request timeout on every call, and since injection follows the last `view_image` turn every new user message re-sent them and timed out the same way. A model call that carried image context and timed out (`APITimeoutError`, `ReadTimeout`, ... anywhere in the cause chain) is now retried once without the images and with a text note saying why, so an oversized image context degrades to text instead of repeating the timeout; any other error, or a timeout on a call without images, propagates unchanged.
- Pillow is transitive (markitdown[all] via pdfplumber and python-pptx). If it disappears, images pass through unchanged and `TestManyImageLimits` fails.
- Tests: `TestManyImageLimits` (downscale and label, unchanged under the limit, JPEG vs transparent PNG, most-recent cap, re-view order, describe path) and `TestTimeoutRetryWithoutImages` (sync, async with a wrapped cause, non-timeout, no images) in `backend/tests/test_view_image_middleware.py`.
- Delete-when (since 2026-10-25): upstream downscales injected images to a long-edge limit and retries a timed-out image-carrying call without the images.
- Upstream status: candidate for an upstream PR.
- Sync 2026-10-10: re-applied on upstream's blob-backed view_image (#6160/#6159), host-path binding (#5824) and sandbox authorization (#5799); the timeout retry without images is wired into the sync and async paths after the authorization check. Not redundant: upstream changed where image bytes live, not how many are sent or at what size.
- Sync 2026-10-25: THINNED onto upstream #6828/#6829 (8ca2910b3, 4fc0d8fb3: a per-request budget of the 4 newest images within 28 MiB and a recency reducer). Dropped: our `_MAX_CONTEXT_IMAGES`, `_recent_viewed_images()`, the "N earlier viewed image(s) not re-sent" line, the `merge_viewed_images` edit in `thread_state.py` (upstream's identical reducer taken; that file now carries only #101), and the tests `test_only_the_most_recent_images_are_resent`, `test_reviewing_an_image_moves_it_to_the_recent_end` and `TestMergeViewedImages.test_revisited_path_becomes_most_recent` (upstream's `test_updated_key_moves_to_end` covers it). Kept: the 1568 px long-edge downscale (`_fit_image_edge`, JPEG q85 opaque, PNG transparent; works on Pillow 13.0.0), applied inside upstream's admission loop after the size and digest checks with the label appended to upstream's bullet (upstream's byte budget still counts the original size, which is conservative), and the timeout retry without images (`_is_timeout`, `_without_images_after_timeout`), unchanged.

## Patch #98

**Patch #98 - A lead-agent hard stop ends with a tool-free answer turn** (2026-09-30)

- Class: argus-additive (new middleware + config model) plus small argus-edits in the three stoppers and the todo completion guard.
- Intent: loop detection, the run deadline and the token budget stop a run by stripping the tool calls off the turn that crossed the limit and appending a notice that promises "a final answer with results collected so far". No further model call happened, so the stripped tool-calling turn was the answer: its text is usually empty (local-qwen emits `"\n\n"`) and the user got the notice alone. atlas-ajoy thread e870a301 was stopped at the 12th distinct `code_search_code` call, one call after it had found the answer; in the 30 days to 2026-09-30, 19 of 32 `loop_capped` and 8 of 29 `time_capped` runs ended that way. The stoppers now stamp the stub (`deerflow_forced_stop`: reason + notice). `ForcedStopSynthesisMiddleware`, registered before them so reverse-order `after_model` runs it last, removes the stub (`RemoveMessage`) and jumps back to the model once. That call has no tools bound (not `tool_choice="none"`: LiteLLM `gpt-5.6-luna` with reasoning effort rejects it, while every route tested accepts tool history with no tools) and a non-persisted instruction to answer from what was gathered and say what is unfinished. The response is stamped `deerflow_forced_stop_synthesis`, which the token budget and deadline skip (both re-fire on every turn while over their limit), and which the todo guard treats as terminal. One synthesis per run. A raising or blank synthesis (after `EmptyFinalRetryMiddleware`'s one retry, which it wraps) returns the stored notice: the pre-patch outcome. Lead agent only; subagent banners go to the lead, which synthesizes, and the subagent turn budget treats jumping hooks as unbounded. `stop_reason` is unchanged. Kill switch: `forced_stop_synthesis.enabled` (default true).
- Files: `backend/packages/harness/deerflow/agents/middlewares/forced_stop_synthesis_middleware.py` (NEW), `backend/packages/harness/deerflow/config/forced_stop_synthesis_config.py` (NEW), `backend/packages/harness/deerflow/config/app_config.py` (one field), `backend/packages/harness/deerflow/agents/lead_agent/agent.py` (registration), `backend/packages/harness/deerflow/agents/middlewares/{loop_detection,run_deadline,token_budget,todo}_middleware.py` (EDITED)
- Tests: `backend/tests/test_forced_stop_synthesis.py` (real `create_agent` graphs, incl. the `ThreadState` reducer; fallback on raise and on blank; no `run_id`; stoppers skip the synthesis; todo guard), `backend/tests/test_lead_agent_model_resolution.py` (placement before the stoppers, kill switch)
- Delete-when: upstream's hard stops make a synthesis call of their own.
- Upstream status: candidate (the promise in upstream's own notice text is the bug).
- Sync 2026-10-25: #37 now retries only filler finals and leaves empty ones to upstream #5080's model-boundary retry, which an empty synthesis never reaches (this middleware replaces it with the notice first). So `ForcedStopSynthesisMiddleware` retries an empty synthesis once itself (`_needs_retry`: no visible text, attended run, in the sync and async wrap); a filler synthesis still gets #37's retry, and unattended runs get neither, as before. User-visible behaviour is unchanged. Tests: `test_forced_stop_synthesis.py` (+ filler synthesis retried once, unattended blank synthesis not retried, empty synthesis retried once here).

## Patch #99

**Patch #99 - `AioSandbox.grep` falls back to shell grep when `/v1/file/grep` is missing** (2026-09-30)

- Class: argus-edit (`community/aio_sandbox/aio_sandbox.py`, `AioSandbox.grep` plus two helpers).
- Intent: upstream #4512 (`d455a181`) moved `AioSandbox.grep` onto `file.grep_files` (`POST /v1/file/grep`). The pinned sandbox digest (`742062f9`, a 1.0.0.x build from 2026-01) has no such endpoint (nor `/v1/file/glob`), so every `grep` tool call returned `ApiError 404` from 2026-08-26: 505 of 505 calls, 260 threads, 17 stacks. Models fell back to `bash grep`, so it only showed as wasted calls that also counted toward loop limits. On a 404 the sandbox now remembers the endpoint is missing and runs one GNU `grep -rnHIZ` through its shell: `-P` for regexes (the image's ripgrep has no PCRE2 and rejects the lookarounds the tool accepts), `-F` for literals, `-i` unless case-sensitive, `--exclude-dir` for the exact names in `IGNORE_PATTERNS`, output capped with `head`. The file-name NUL becomes a newline (the shell output path strips control characters), so names containing `:` still parse. Both paths share one filter/cap helper, so root-boundary, ignore, glob and truncation semantics are identical. Other `ApiError`s still raise; a shell `Error:` reply raises instead of reading as "no matches". Verified live against the pinned image (colons in names, lookahead, single-file path, glob, cap, quoting).
- Tests: `backend/tests/test_sandbox_search_tools.py` (404 fallback, remembered endpoint, literal/case/quoting, truncation, shell error, non-404 re-raise)
- Delete-when: the pinned sandbox image serves `/v1/file/grep` (bump the digest in VERSIONS.md and drop this).
- Sync 2026-11-28: re-expressed around upstream #8720. The API request keeps upstream's shape (the glob's basename as `include`) inside our 404 guard; the shell fallback, which the pinned sandbox always takes, gets the same `--include` pre-filter and, under `/mnt/user-data`, upstream's `USER_DATA_IGNORE_PATTERNS`, so uploaded logs and caches stay searchable. Both paths share `_collect_grep_matches`, which now normalizes paths and passes `glob` and `user_data` to `should_ignore_path_under_root`. Upstream's new `/v1/file/glob` call 404s on the pinned image too and falls back to its own `_glob_via_find`; acropolis `sandbox-api-check` lists it as a known fallback.

## Patch #100

**Patch #100 - Layer 2 frequency stop stretches while a search tool keeps finding new results** (2026-09-30)

- Class: argus-edit (`loop_detection_middleware.py`) + two config fields (`loop_detection_config.py`); upstream default unchanged (empty list).
- Intent: all 24 loop-detection hard stops in the 30 days to 2026-09-30 were Layer 2 volume caps on read-only search tools (`code_search_code` 11, `atlas_knowledge` 6, `web_search` 3, `bq_query` 3, `web_search_exa` 1); none were Layer 1 identical-call loops. Patches #68/#69 gate only Layer 1 on result meta. Tools listed in `fresh_result_extension_tools` now downgrade the Layer 2 hard stop to an escalating warning (`downgrade="fresh_results"`, never marked warned) while the tool's latest result is `success` with at least 10 words and is not a near-duplicate of its recent results (same Jaccard helpers/threshold as #69), up to `fresh_result_extension_factor` x the hard limit (default 2.0; 1.0 disables). A no-results reply (`partial_success`), an error, a ToolProgress block, missing meta, a short or near-duplicate result all keep the stop. Opt-in per tool because fresh output is new information for a search tool but not for `bash`. The frequency window is sized to the ceiling so it is reachable.
- Tests: `TestFreshResultExtension` in `backend/tests/test_loop_detection_middleware.py`
- Delete-when: upstream makes Layer 2 result-aware.
- Sync 2026-11-21: RETIRED. Upstream #8248: the frequency layer never stops a run. `fresh_result_extension_tools` and `fresh_result_extension_factor` still load and are ignored.

## Patch #101

**Patch #101 - Parallel sandbox re-acquires in one step reduce instead of crashing the run** (2026-10-01)

- Class: argus-edit (`merge_sandbox` and `SandboxState` in `thread_state.py`; `_attach_sandbox_update` and its two call sites in `sandbox/middleware.py`); generic-upstreamable.
- Intent: when a thread's recorded sandbox is gone (idle-reaped overnight, or a repaired checkpoint whose sandbox was foreign), each sandbox tool call lazily re-acquires one and `SandboxMiddleware.wrap_tool_call` persisted it as `Overwrite({"sandbox_id": new})`. Parallel tool calls are separate tasks in one super-step, and LangGraph's `BinaryOperatorAggregate` refuses a second `Overwrite` in a super-step, so the whole run died with `InvalidUpdateError: Can receive only one Overwrite value per super-step` (atlas-thomas, 2026-09-30, twice in 14 days). The tool-call path now writes `{"sandbox_id": new, "replaces": old}`; `merge_sandbox` accepts it only while the channel still holds `old`, strips the marker, and treats the siblings' identical writes as idempotent. Any other conflict still raises (fail closed). The `before_agent` paths keep `Overwrite`: they run once per step and cannot collide.
- Tests: `test_replacement_*` and `test_parallel_reacquires_in_one_step_reduce_to_one_value` (a real `BinaryOperatorAggregate` channel, plus `test_parallel_overwrites_in_one_step_still_raise_upstream` pinning why) in `backend/tests/test_thread_state_reducers.py`; `test_wrap_tool_call_replaces_a_repaired_checkpoint_sandbox` and `test_network_prompt_preserves_repaired_checkpoint_replacement` in `backend/tests/test_sandbox_middleware.py`.
- Delete-when: upstream stops using `Overwrite` for tool-call sandbox writes, or LangGraph accepts identical `Overwrite` values in one super-step.
- Upstream status: candidate for an upstream PR (the bug is upstream's; the fix is self-contained).
- Sync 2026-10-25: unchanged; with #97's reducer edit and #124/#132 gone, this patch is the only fork carry left in `thread_state.py` (`merge_sandbox`/`replaces`) and in `sandbox/middleware.py` (`replaces` in `_attach_sandbox_update`).
- Sync 2026-12-12: `replaces=prev_sandbox_id` is re-applied inside upstream #8931/#8890's lease-scope wrapper in place of upstream's `overwrite=`. The Delete-when is unmet: upstream still wraps tool-call sandbox writes in `Overwrite`.

## Patch #102

**Patch #102 - Telegram /f/ report links name the thread's storage bucket** (2026-10-04)

- Class: argus-edit (`_file_url` and `present_artifacts` in `app/channels/_artifact_presenter.py`; the presenter call in `_prepare_artifact_delivery`, `app/channels/manager.py`). Extends #10.
- Intent: the presenter minted `https://<stack>/f/<thread>/<file>`. The Argus stack nginx maps that two-segment form to the pre-isolation `users/default/threads/` bucket, while Telegram threads live under the chat id's bucket, so every auto-minted Telegram report link 404'd with the file on disk (atlas-nicholas, 2026-10-04). `_prepare_artifact_delivery` now passes the storage user id it resolved the attachments with (falling back to the effective user, as `_resolve_attachments` does), and the presenter builds the three-segment `/f/<user>/<thread>/<file>` link. The two-segment form remains only for a caller that passes no user.
- Tests: `test_telegram_link_with_user_has_three_segments`, `test_delivery_telegram_link_names_the_storage_bucket`, `test_delivery_telegram_without_user_uses_effective_user` (and the updated `test_delivery_telegram_produces_remote_link`) in `backend/tests/test_artifact_presenter.py`.
- Delete-when: #10 is retired.
- Upstream status: none (Argus-only, the `/f/` fileserver is Argus nginx).

## Patch #103

**Patch #103 - Open tabs stream runs they did not start** (2026-10-05)

- Class: argus-new (`backend/packages/harness/deerflow/runtime/runs/live_activity.py`, `backend/app/gateway/routers/thread_live.py`, `frontend/src/core/threads/live-activity.ts`) plus two hook lines in `RunManager.create_or_reject` and `RunManager.set_status` (`runtime/runs/manager.py`), the router registration in `app/gateway/app.py`, and the bridge mounted in `frontend/src/app/workspace/workspace-content.tsx`.
- Intent: a tab streamed only the runs it started, or one it found active when it loaded (the `activeRunId` rejoin). A run started anywhere else (a build wake-up from the Argus host, a Telegram message, a scheduled playbook, another tab) never reached a tab that already had the thread open; the reply appeared only after a reload. The run manager publishes `{thread_id, run_id, status, user_id, updated_at, origin_kind}` on admission and on every status change to an in-process hub (one gateway worker per stack sees every run). `GET /api/threads/activity` streams those as Server-Sent Events, filtered to runs stamped with the viewer's id or on threads the viewer owns, with a heartbeat every 25 s (under nginx's 600 s timeout) and no content and no replay. The workspace mounts one subscriber per visible tab: a run event invalidates `["thread", id]` (the runs list, so the existing rejoin effect joins and streams the reply), a terminal one also the thread's message history, and, for interactive runs (`origin_kind` null), a debounced sidebar refresh. A hidden tab closes its stream and resyncs when shown; errors back off from 2 s to 5 min. A subscriber that falls 256 events behind gets one `resync` instead of blocking the run path.
- Tests: `backend/tests/test_thread_live_activity.py` (fan-out and unsubscribe, a slow subscriber resyncs, the run manager publishes pending/running/success, events carry no content, `origin_kind`, visibility by stamp or thread owner, `/activity` routed before `/{thread_id}`, upstream's `/api/thread-activity` still registered), `frontend/tests/unit/core/threads/live-activity.dom.test.tsx` (invalidations per status, a foreign run refetches the runs and the sidebar, a server-started run leaves the sidebar to upstream, hidden tab closes and resyncs, back-off).
- Delete-when: upstream offers a live (pushed) run activity stream that covers interactive runs started in another tab and drives the open thread's rejoin.
- Upstream status: candidate (generic: any multi-client or background-run deployment hits it).
- Sync 2026-10-10: first merged on the synced base (fork PR #85 never merged; this replaces it). Upstream added its own `routers/thread_activity.py` (`GET /api/thread-activity`) and `core/threads/activity.ts`: a feed POLLED every 15 s on the run-change clock that tells the sidebar about SERVER-started runs (schedule, IM channel, GitHub, extension, MCP notification) and per-user read state; it skips interactive runs and never invalidates an open thread's runs or messages. Ours moved to `live_activity.py` / `thread_live.py` / `live-activity.ts` (route path unchanged, under the `^/api/threads` nginx location) and leaves the sidebar refresh of server-started runs to upstream's feed (events carry `origin_kind`).

---

## Patch #104

**Patch #104 - Sandbox shell commands never wait on a prompt, and a silence stop says what it means** (2026-10-06)

- Class: argus-edit (`AioSandbox._noninteractive`, `_exec_shell` and the `no_change_timeout` branch of `_render_shell_output` in `community/aio_sandbox/aio_sandbox.py`; two bullets in the `bash` tool docstring, `sandbox/tools.py`).
- Intent: atlas-nicholas thread a8946aaf (2026-10-06), six `bash` calls in one morning ended "no output change for 605 seconds". Two causes in the pinned sandbox image (`742062f9`): its `/v1/shell/exec` drops `no_change_timeout`/`hard_timeout` and uses its own 120 s no-change limit (so `sleep 150` or `sleep 200` in one call always trips, and the 605 in the notice is wrong for this image), and the shell is a tmux pane whose stdin is a terminal (so `rm` on a write-protected file waited for a `y` nobody typed). Each command on the legacy shell path now runs as `{ <cmd>\n} </dev/null`: a brace group, so `cd` and exports still persist, with the newline keeping a trailing heredoc terminator on its own line; comment-only commands and a trailing line continuation pass unchanged. The `bash.exec` path already does `exec < /dev/null` upstream (#6117). The no-change notice keeps upstream's sentence and adds what this image does (stops waiting after about 120 s, does not kill the command) and what to do (waits under 100 s, background plus short polls); the `bash` docstring says the same and asks for non-interactive flags.
- Tests: `TestNoninteractiveShell` in `backend/tests/test_aio_sandbox.py` (grouping, heredoc, pass-through cases, a real `bash` run of a wrapped `rm`, the notice); three scoped-session tests and `test_aio_sandbox_no_env_leaves_command_unchanged` (`backend/tests/test_github_token_plumbing.py`) compare against the wrapped command.
- Delete-when: the pinned sandbox image honours `no_change_timeout` and runs shell commands without a terminal stdin (bump the digest in acropolis VERSIONS.md, re-check, then drop the wrapper and the guidance).
- Upstream status: none (the wrapper works around our pinned image; upstream's own fix is the newer image).
- Sync 2026-10-10: commands that run `shopt`, `alias` or `enable` are sent unwrapped: bash parses a brace group whole, so an `extglob` pattern or an alias defined earlier in the same command would no longer parse (upstream's new tests caught it). Upstream keeps terminal stdin only for its Lark broker shim, which Argus does not run. Tests: `test_parse_time_builtins_are_sent_as_is`; upstream's stdin and warm-pool tests expect the wrapped command.
- Sync 2026-10-25: kept, and `_noninteractive` now also hosts #1 (history expansion and the long-line guard: base64 `eval` heredoc for a body with `!` or a line over 2,000 bytes, and `_pane_refusal` in `_exec_shell` for what the pane would drop); see #1 for the measured limits. Upstream #6782 only makes `bash_tool` pass `bash_command_timeout` explicitly; AIO already got the same 600 s through the provider default (`aio_sandbox_provider.py` `_default_command_timeout`), so it still sends `hard_timeout` 600 / `no_change_timeout` 605, which the pinned image ignores, and the "about 120 s" guidance stays true.
- Sync 2026-11-21: see #1: the owned shell gets the `</dev/null` brace group too.

