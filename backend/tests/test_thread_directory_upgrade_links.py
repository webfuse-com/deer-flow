"""[argus patch #181] The thread-directory upgrade skips links that stay inside the data volume.

Argus's Telegram owner migration (2026-10-11) moved Telegram threads into the
owner's bucket and left a relative link at each old path. Upstream #8829's
startup upgrade refused every link, so a gateway on such a volume never
started (the 2026-12-12 canary). Links out of the volume still refuse.
"""

import os
from pathlib import Path

import pytest

from deerflow.persistence.thread_meta.directory_upgrade import _MARKER, _RECOVERY, classify_thread_directories, upgrade_user_thread_root

OWNER = "be2f7bd7-ce68-4c6b-8f31-2f6b5fd357dd"
TELEGRAM = "8726302666"
MOVED = "02439cbe-4792-4604-a22e-1d99874070c3"
OWN = "3715e846-e4a9-4a5e-ade8-e6cc3ffc292d"


def _thread(root: Path, user: str, thread_id: str, text: str = "report") -> Path:
    path = root / "users" / user / "threads" / thread_id
    (path / "user-data" / "outputs").mkdir(parents=True)
    (path / "user-data" / "outputs" / "report.md").write_text(text)
    return path


def _alias(root: Path, user: str, thread_id: str, target_user: str) -> Path:
    link = root / "users" / user / "threads" / thread_id
    link.parent.mkdir(parents=True, exist_ok=True)
    os.symlink(f"../../{target_user}/threads/{thread_id}", link)
    return link


def test_a_telegram_owner_migration_alias_is_left_in_place(tmp_path: Path):
    target = _thread(tmp_path, OWNER, MOVED)
    link = _alias(tmp_path, TELEGRAM, MOVED, OWNER)

    upgrade_user_thread_root(tmp_path, [(MOVED, OWNER)])

    assert (tmp_path / _MARKER).is_file()
    assert link.is_symlink() and link.resolve() == target.resolve()
    assert (link / "user-data" / "outputs" / "report.md").read_text() == "report"
    assert not (tmp_path / "users" / TELEGRAM / "threads" / _RECOVERY).exists()
    assert not (tmp_path / "users" / OWNER / "threads" / _RECOVERY).exists()


def test_an_alias_beside_a_thread_the_bucket_owns_quarantines_nothing(tmp_path: Path):
    _thread(tmp_path, OWNER, MOVED)
    _alias(tmp_path, TELEGRAM, MOVED, OWNER)
    own = _thread(tmp_path, TELEGRAM, OWN)

    # The alias's thread is also recorded under the Telegram user: an alias is
    # no spelling of it, so the group is not ambiguous.
    upgrade_user_thread_root(tmp_path, [(MOVED, TELEGRAM), (OWN, TELEGRAM)])

    assert own.is_dir() and not (tmp_path / "users" / TELEGRAM / "threads" / _RECOVERY).exists()


def test_a_dangling_alias_inside_the_volume_is_skipped(tmp_path: Path):
    (tmp_path / "users" / OWNER / "threads").mkdir(parents=True)
    link = _alias(tmp_path, TELEGRAM, MOVED, OWNER)

    upgrade_user_thread_root(tmp_path, [])

    assert link.is_symlink() and (tmp_path / _MARKER).is_file()


def test_unrecorded_directories_are_still_preserved_for_recovery(tmp_path: Path):
    """Upstream's quarantine of a directory no row accounts for is unchanged."""
    _thread(tmp_path, OWNER, MOVED)
    _alias(tmp_path, "default", MOVED, OWNER)
    orphan = _thread(tmp_path, "default", OWN, text="orphan")

    upgrade_user_thread_root(tmp_path, [(MOVED, OWNER)])

    kept = tmp_path / "users" / "default" / "threads" / _RECOVERY / OWN
    assert not orphan.exists() and (kept / "user-data" / "outputs" / "report.md").read_text() == "orphan"
    assert (tmp_path / "users" / "default" / "threads" / MOVED).is_symlink()


def test_a_link_out_of_the_volume_still_refuses_the_upgrade(tmp_path: Path):
    root = tmp_path / "volume"
    outside = tmp_path / "elsewhere" / MOVED
    (outside / "user-data").mkdir(parents=True)
    bucket = root / "users" / TELEGRAM / "threads"
    bucket.mkdir(parents=True)
    os.symlink(outside, bucket / MOVED)

    with pytest.raises(ValueError, match="Cannot migrate linked thread storage"):
        upgrade_user_thread_root(root, [(MOVED, TELEGRAM)])
    assert not (root / _MARKER).exists()


def test_a_linked_bucket_still_refuses_the_upgrade(tmp_path: Path):
    _thread(tmp_path, OWNER, MOVED)
    (tmp_path / "users" / TELEGRAM).mkdir(parents=True)
    os.symlink(f"../{OWNER}/threads", tmp_path / "users" / TELEGRAM / "threads")

    with pytest.raises(ValueError, match="Cannot migrate linked thread storage"):
        upgrade_user_thread_root(tmp_path, [(MOVED, OWNER)])


def test_classification_without_an_alias_root_keeps_refusing_links(tmp_path: Path):
    """scripts/migrate_user_isolation.py classifies legacy trees without a volume root."""
    _thread(tmp_path, OWNER, MOVED)
    _alias(tmp_path, TELEGRAM, MOVED, OWNER)

    with pytest.raises(ValueError, match="Cannot migrate linked thread storage"):
        list(classify_thread_directories(tmp_path / "users" / TELEGRAM / "threads", [MOVED]))
