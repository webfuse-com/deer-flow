"""Bounded multi-file inspect and optimistic patch tools."""

import hashlib
import json
from pathlib import Path
from types import SimpleNamespace

from deerflow.constants import WRITE_ELISION_PLACEHOLDER_TEMPLATE
from deerflow.sandbox.local.local_sandbox import LocalSandbox
from deerflow.sandbox.tools import workspace_inspect_tool, workspace_patch_tool


def _sha(content: str) -> str:
    return hashlib.sha256(content.encode("utf-8")).hexdigest()


def _runtime(tmp_path: Path) -> SimpleNamespace:
    for subdir in ("workspace", "uploads", "outputs"):
        (tmp_path / subdir).mkdir(parents=True, exist_ok=True)
    return SimpleNamespace(
        state={
            "sandbox": {"sandbox_id": "local:workspace-batch"},
            "thread_data": {
                "workspace_path": str(tmp_path / "workspace"),
                "uploads_path": str(tmp_path / "uploads"),
                "outputs_path": str(tmp_path / "outputs"),
            },
        },
        context={"thread_id": "workspace-batch"},
    )


def _wire(monkeypatch) -> None:
    monkeypatch.setattr("deerflow.sandbox.tools.ensure_sandbox_initialized", lambda runtime: LocalSandbox("workspace-batch"))
    monkeypatch.setattr("deerflow.sandbox.tools.ensure_thread_directories_exist", lambda runtime: None)


def test_workspace_inspect_returns_content_and_versions(tmp_path, monkeypatch) -> None:
    _wire(monkeypatch)
    runtime = _runtime(tmp_path)
    (tmp_path / "workspace" / "a.txt").write_text("alpha\n", encoding="utf-8")
    (tmp_path / "workspace" / "b.txt").write_text("beta\n", encoding="utf-8")

    result = json.loads(
        workspace_inspect_tool.func(
            runtime=runtime,
            description="inspect related files",
            files=[{"path": "/mnt/user-data/workspace/a.txt"}, {"path": "/mnt/user-data/workspace/b.txt"}],
        )
    )

    assert [item["content"] for item in result["files"]] == ["alpha\n", "beta\n"]
    assert result["files"][0]["sha256"] == _sha("alpha\n")


def test_workspace_patch_changes_multiple_files_atomically(tmp_path, monkeypatch) -> None:
    _wire(monkeypatch)
    runtime = _runtime(tmp_path)
    a = tmp_path / "workspace" / "a.txt"
    b = tmp_path / "workspace" / "b.txt"
    a.write_text("alpha\n", encoding="utf-8")
    b.write_text("beta\n", encoding="utf-8")

    result = json.loads(
        workspace_patch_tool.func(
            runtime=runtime,
            description="apply one edit plan",
            edits=[
                {
                    "path": "/mnt/user-data/workspace/a.txt",
                    "expected_sha256": _sha("alpha\n"),
                    "replacements": [{"old_str": "alpha", "new_str": "ALPHA"}],
                },
                {
                    "path": "/mnt/user-data/workspace/b.txt",
                    "expected_sha256": _sha("beta\n"),
                    "replacements": [{"old_str": "beta", "new_str": "BETA"}],
                },
            ],
        )
    )

    assert result["status"] == "success"
    assert a.read_text(encoding="utf-8") == "ALPHA\n"
    assert b.read_text(encoding="utf-8") == "BETA\n"


def test_workspace_patch_rejects_stale_plan_before_any_write(tmp_path, monkeypatch) -> None:
    _wire(monkeypatch)
    runtime = _runtime(tmp_path)
    a = tmp_path / "workspace" / "a.txt"
    b = tmp_path / "workspace" / "b.txt"
    a.write_text("changed\n", encoding="utf-8")
    b.write_text("beta\n", encoding="utf-8")

    result = workspace_patch_tool.func(
        runtime=runtime,
        description="reject stale edit plan",
        edits=[
            {
                "path": "/mnt/user-data/workspace/a.txt",
                "expected_sha256": _sha("alpha\n"),
                "replacements": [{"old_str": "changed", "new_str": "ALPHA"}],
            },
            {
                "path": "/mnt/user-data/workspace/b.txt",
                "expected_sha256": _sha("beta\n"),
                "replacements": [{"old_str": "beta", "new_str": "BETA"}],
            },
        ],
    )

    assert result.startswith("Error: Edit 1 version mismatch")
    assert a.read_text(encoding="utf-8") == "changed\n"
    assert b.read_text(encoding="utf-8") == "beta\n"


class _AioLikeSandbox:
    """A remote sandbox the way AIO behaves: a failed read comes back as
    ``Error: ...`` text, and ``marks_read_failures`` is not declared."""

    id = "aio-workspace-batch"
    marks_read_failures = False

    def __init__(self, files: dict[str, str]) -> None:
        self.files = dict(files)
        self.writes: list[str] = []

    def read_file(self, path: str, start_line: int | None = None, end_line: int | None = None) -> str:
        if path not in self.files:
            return f"Error: File not found: {path}"
        return self.files[path]

    def write_file(self, path: str, content: str, append: bool = False) -> None:
        self.writes.append(path)
        self.files[path] = content


def _wire_aio(monkeypatch, sandbox: _AioLikeSandbox) -> SimpleNamespace:
    monkeypatch.setattr("deerflow.sandbox.tools.ensure_sandbox_initialized", lambda runtime: sandbox)
    monkeypatch.setattr("deerflow.sandbox.tools.ensure_thread_directories_exist", lambda runtime: None)
    monkeypatch.setattr("deerflow.sandbox.tools.get_sandbox_provider", lambda: SimpleNamespace(get=lambda sandbox_id: sandbox))
    return SimpleNamespace(state={"sandbox": {"sandbox_id": sandbox.id}}, context={"thread_id": "workspace-batch"})


def test_workspace_inspect_reports_a_failed_aio_read_instead_of_hashing_it(monkeypatch) -> None:
    """[argus patch #73] Sync 2026-12-12 (upstream #9074): the error text of a
    failed read is not file content and gets no version hash."""
    sandbox = _AioLikeSandbox({})
    runtime = _wire_aio(monkeypatch, sandbox)

    result = json.loads(workspace_inspect_tool.func(runtime=runtime, description="inspect", files=[{"path": "/mnt/user-data/workspace/missing.txt"}]))

    entry = result["files"][0]
    assert "sha256" not in entry and "content" not in entry
    assert entry["error"] == "Error: File not found: /mnt/user-data/workspace/missing.txt"


def test_workspace_patch_refuses_to_write_back_a_failed_aio_read(monkeypatch) -> None:
    """[argus patch #73] Sync 2026-12-12 (upstream #9074): a plan whose hash
    matches the error text must not edit that text into a new file."""
    sandbox = _AioLikeSandbox({})
    runtime = _wire_aio(monkeypatch, sandbox)
    path = "/mnt/user-data/workspace/missing.txt"
    error_text = f"Error: File not found: {path}"

    result = workspace_patch_tool.func(
        runtime=runtime,
        description="patch a file that could not be read",
        edits=[{"path": path, "expected_sha256": _sha(error_text), "replacements": [{"old_str": "File not found", "new_str": "Data"}]}],
    )

    assert result.startswith(f"Error: Edit 1 could not read {path}: Error: File not found")
    assert sandbox.writes == []


def test_workspace_patch_refuses_a_read_only_root_on_any_provider(monkeypatch) -> None:
    """[argus patch #73] Sync 2026-12-12 (upstream #8589): /mnt/skills is
    read-only whatever the provider; the local-only path check never ran on AIO."""
    path = "/mnt/skills/public/demo/SKILL.md"
    sandbox = _AioLikeSandbox({path: "name: demo\n"})
    runtime = _wire_aio(monkeypatch, sandbox)

    result = workspace_patch_tool.func(
        runtime=runtime,
        description="edit a skill",
        edits=[{"path": path, "expected_sha256": _sha("name: demo\n"), "replacements": [{"old_str": "demo", "new_str": "owned"}]}],
    )

    assert result == f"Error: Edit 1: Write access to skills path is not allowed: {path}"
    assert sandbox.writes == []
    assert sandbox.files[path] == "name: demo\n"


def test_workspace_patch_refuses_placeholder_text_as_new_content(tmp_path, monkeypatch) -> None:
    """[argus patch #73] Sync 2026-12-12 (upstream #8834): a copied elision
    placeholder is framework text, never a file's new content."""
    _wire(monkeypatch)
    runtime = _runtime(tmp_path)
    a = tmp_path / "workspace" / "a.txt"
    a.write_text("alpha\n", encoding="utf-8")
    placeholder = WRITE_ELISION_PLACEHOLDER_TEMPLATE.format(chars=1200)

    result = workspace_patch_tool.func(
        runtime=runtime,
        description="paste a placeholder",
        edits=[{"path": "/mnt/user-data/workspace/a.txt", "expected_sha256": _sha("alpha\n"), "replacements": [{"old_str": "alpha", "new_str": placeholder}]}],
    )

    assert result.startswith("Error: workspace_patch edit 1 replacement 1 new_str is the tool-call elision placeholder")
    assert a.read_text(encoding="utf-8") == "alpha\n"
