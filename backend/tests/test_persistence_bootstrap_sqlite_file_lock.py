"""[argus patch #180] Cross-process SQLite bootstrap lock.

Two uvicorn workers of one Gateway share one SQLite file. Before this patch
each held only its own in-process lock, so on 2026-11-28 both upgraded pythia's
database 0058 -> 0064 at once and one worker died on ``table coord_task_grants
already exists``. ``_sqlite_file_lock`` holds an ``flock`` on a lock file beside
the database for the whole bootstrap.
"""

from __future__ import annotations

import asyncio
import fcntl
import os
import subprocess
import sys
import textwrap
import time
from pathlib import Path

import pytest
import sqlalchemy as sa
from alembic import command
from sqlalchemy.ext.asyncio import create_async_engine

import deerflow.persistence.models  # noqa: F401
from deerflow.persistence.bootstrap import (
    _get_alembic_config,
    _get_head_revision,
    _sqlite_file_lock_path,
    bootstrap_schema,
)

HEAD = _get_head_revision()
BASELINE = "0001_baseline"
BACKEND_DIR = Path(__file__).resolve().parents[1]


def _url(db: Path) -> str:
    return f"sqlite+aiosqlite:///{db.as_posix()}"


async def _alembic_version(engine) -> str | None:
    async with engine.connect() as conn:
        tables = await conn.run_sync(lambda c: set(sa.inspect(c).get_table_names()))
        if "alembic_version" not in tables:
            return None
        return (await conn.execute(sa.text("SELECT version_num FROM alembic_version"))).scalar()


def test_lock_file_sits_beside_a_file_database(tmp_path: Path) -> None:
    db = tmp_path / "deerflow.db"
    engine = create_async_engine(_url(db))
    assert _sqlite_file_lock_path(engine) == tmp_path / "deerflow.db.bootstrap.lock"


@pytest.mark.parametrize("url", ["sqlite+aiosqlite:///:memory:", "sqlite+aiosqlite://"])
def test_in_memory_database_has_no_lock_file(url: str) -> None:
    assert _sqlite_file_lock_path(create_async_engine(url)) is None


@pytest.mark.asyncio
async def test_bootstrap_waits_while_another_holder_has_the_file_lock(tmp_path: Path) -> None:
    db = tmp_path / "deerflow.db"
    engine = create_async_engine(_url(db))
    # A second open file description conflicts with flock even inside one
    # process, so this stands in for another worker holding the lock.
    holder = os.open(db.with_name(db.name + ".bootstrap.lock"), os.O_RDWR | os.O_CREAT, 0o600)
    try:
        fcntl.flock(holder, fcntl.LOCK_EX)
        task = asyncio.create_task(bootstrap_schema(engine, backend="sqlite"))
        await asyncio.sleep(1.0)
        assert not task.done()
        assert await _alembic_version(engine) is None
        fcntl.flock(holder, fcntl.LOCK_UN)
        await asyncio.wait_for(task, timeout=60)
        assert await _alembic_version(engine) == HEAD
    finally:
        os.close(holder)
        await engine.dispose()


@pytest.mark.asyncio
async def test_cancelled_waiter_leaves_the_lock_free(tmp_path: Path) -> None:
    db = tmp_path / "deerflow.db"
    engine = create_async_engine(_url(db))
    holder = os.open(db.with_name(db.name + ".bootstrap.lock"), os.O_RDWR | os.O_CREAT, 0o600)
    try:
        fcntl.flock(holder, fcntl.LOCK_EX)
        task = asyncio.create_task(bootstrap_schema(engine, backend="sqlite"))
        await asyncio.sleep(0.5)
        task.cancel()
        with pytest.raises(asyncio.CancelledError):
            await task
        fcntl.flock(holder, fcntl.LOCK_UN)
        await asyncio.wait_for(bootstrap_schema(engine, backend="sqlite"), timeout=60)
        assert await _alembic_version(engine) == HEAD
    finally:
        os.close(holder)
        await engine.dispose()


_WORKER = textwrap.dedent(
    """
    import asyncio, pathlib, sys, time
    from sqlalchemy.ext.asyncio import create_async_engine
    import deerflow.persistence.models  # noqa: F401
    from deerflow.persistence.bootstrap import bootstrap_schema

    url, ready, go = sys.argv[1:4]
    pathlib.Path(ready).touch()
    while not pathlib.Path(go).exists():
        time.sleep(0.01)

    async def main():
        engine = create_async_engine(url)
        try:
            await bootstrap_schema(engine, backend="sqlite")
        finally:
            await engine.dispose()

    asyncio.run(main())
    """
)


def test_two_worker_processes_upgrade_one_file_without_a_race(tmp_path: Path) -> None:
    """The 2026-11-28 shape: two processes upgrade the same versioned file at once."""
    db = tmp_path / "deerflow.db"
    command.upgrade(_get_alembic_config(create_async_engine(_url(db))), BASELINE)

    go = tmp_path / "go"
    ready = [tmp_path / f"ready-{n}" for n in range(2)]
    workers = [
        subprocess.Popen(
            [sys.executable, "-c", _WORKER, _url(db), str(flag), str(go)],
            cwd=BACKEND_DIR,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
        )
        for flag in ready
    ]
    try:
        deadline = time.monotonic() + 120
        while not all(flag.exists() for flag in ready):
            assert time.monotonic() < deadline, "workers never got ready"
            assert all(worker.poll() is None for worker in workers), [worker.communicate()[0] for worker in workers]
            time.sleep(0.05)
        go.touch()
        outputs = [worker.communicate(timeout=240)[0] for worker in workers]
    finally:
        for worker in workers:
            if worker.poll() is None:
                worker.kill()

    assert [worker.returncode for worker in workers] == [0, 0], outputs

    async def version() -> str | None:
        engine = create_async_engine(_url(db))
        try:
            return await _alembic_version(engine)
        finally:
            await engine.dispose()

    assert asyncio.run(version()) == HEAD
