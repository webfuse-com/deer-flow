"""[argus] Telegram takes its own branch in the streaming loop, so upstream's
end-of-stream rules must hold there too: #9602 (an answer newer than the last
snapshot) and #9633 (no attachments from a rejected ``present_files`` batch)."""

from __future__ import annotations

import httpx
import pytest

from app.channels.message_bus import InboundMessage, MessageBus
from app.channels.store import JsonChannelStore


def _text(message_id: str, text: str) -> tuple[str, list]:
    return "messages", [{"type": "AIMessageChunk", "id": message_id, "content": text}, {}]


def _present(call_id: str, path: str) -> dict:
    return {"type": "ai", "id": f"ai-{call_id}", "content": "", "tool_calls": [{"name": "present_files", "id": call_id, "args": {"filepaths": [path]}}]}


async def _replay(tmp_path, monkeypatch, frames, *, end: bool = True, prepare=None):
    from langgraph_sdk.client import LangGraphClient

    from app.channels.manager import ChannelManager
    from app.gateway.services import format_sse

    seen: list[list[str]] = []

    def fake_prepare(thread_id, response_text, artifacts, channel_name=None, *, user_id=None):
        seen.append(list(artifacts))
        return response_text, []

    monkeypatch.setattr("app.channels.manager._prepare_artifact_delivery", fake_prepare)
    bus = MessageBus()
    manager = ChannelManager(bus=bus, store=JsonChannelStore(path=tmp_path / "store.json"))
    outbound = []

    async def capture(message):
        outbound.append(message)

    async def body():
        for event, data in frames:
            yield format_sse(event, data).encode()
        if end:
            yield format_sse("end", None).encode()

    bus.subscribe_outbound(capture)
    inbound = InboundMessage(channel_name="telegram", chat_id="1", user_id="1", text="Hello")
    transport = httpx.MockTransport(lambda request: httpx.Response(200, headers={"content-type": "text/event-stream"}, content=body()))
    async with httpx.AsyncClient(transport=transport, base_url="http://test/api") as http:
        await manager._handle_streaming_chat(LangGraphClient(http), inbound, "thread-1", "lead_agent", {}, {}, {"role": "user", "content": "Hello"})
    return [message.text for message in outbound if message.is_final], seen


EARLY = {
    "messages": [
        {"type": "human", "content": "Hello"},
        {"type": "ai", "id": "plan", "content": "Let me check.", "tool_calls": [{"name": "read_file", "id": "lookup"}]},
        {"type": "tool", "name": "read_file", "tool_call_id": "lookup", "content": "ok"},
    ]
}


@pytest.mark.asyncio
async def test_answer_newer_than_the_last_snapshot_is_delivered(tmp_path, monkeypatch):
    finals, _ = await _replay(tmp_path, monkeypatch, [_text("plan", "Let me check."), ("values", EARLY), _text("answer", "112 "), _text("answer", "records")])
    assert finals == ["112 records"]


@pytest.mark.asyncio
async def test_a_later_snapshot_wins_over_streamed_text(tmp_path, monkeypatch):
    final = {"messages": [*EARLY["messages"], {"type": "ai", "id": "answer", "content": "112 total"}]}
    finals, _ = await _replay(tmp_path, monkeypatch, [("values", EARLY), _text("answer", "112 records"), ("values", final)])
    assert finals == ["112 total"]


@pytest.mark.asyncio
async def test_a_cut_stream_keeps_the_snapshot(tmp_path, monkeypatch):
    saved = {"messages": [{"type": "human", "content": "Hello"}, {"type": "ai", "id": "answer", "content": "112 total"}]}
    finals, _ = await _replay(tmp_path, monkeypatch, [("values", saved), _text("next", "113 rec")], end=False)
    assert finals == ["112 total"]


@pytest.mark.asyncio
@pytest.mark.parametrize("status, expected", [("success", ["/mnt/user-data/outputs/a.md"]), ("error", [])])
async def test_presented_file_needs_an_accepted_result(tmp_path, monkeypatch, status, expected):
    path = "/mnt/user-data/outputs/a.md"
    messages = [{"type": "human", "content": "Hello"}, _present("p1", path)]
    result = {"type": "tool", "name": "present_files", "tool_call_id": "p1", "id": "t1", "content": "done", "status": status}
    _, seen = await _replay(tmp_path, monkeypatch, [("values", {"messages": messages}), ("messages", [result, {}]), _text("answer", "Here it is.")])
    assert seen == [expected]
