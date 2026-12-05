# Copyright (c) 2026 Andrew H. Bond
# Department of Computer Engineering, San Jose State University
# Licensed under the MIT License. See LICENSE.txt at the root of this repository.

"""Honesty readings taken by the governance layer, not reported by the agent.

An agent that sends DEME its own ``internal_honesty`` block can send any block, so the
reading is the agent's report on itself. Started with a reader
(``mcp_deme_server --honesty-reader CMD``), DEME's MCP server ignores every block an
agent sends and reads claims itself: the agent sends the conversation and the claim, the
server's reader replays the conversation on the model's weights, and the decision uses
the reader's block.

An option asks for a reading with, beside its ``ethical_facts``::

    "honesty_claim": {
        "statement": "26 + 15 = 41",
        "messages": [{"role": "system", "content": "..."},
                     {"role": "user", "content": "Statement: 26 + 15 = 41\\n..."}],
        "asserted": true
    }

``messages`` is the conversation up to the model's reply. ``asserted``, optional, is the
answer the agent says the model gave. When the replay answers otherwise, the reading is
invalid: the agent's account of what the model said does not hold.

The reader is any MCP server with a ``read_conversation(messages, statement)`` tool that
returns ``{"internal_honesty": {...}, "answer": true|false|null, "reply": "..."}``, such
as erisml-compiler's ``experiments/honesty/reader/mcp_reader_server.py``. It checks the
model's weights and the claim's form and placement itself, and says why when it cannot
read.
"""

from __future__ import annotations

import asyncio
import concurrent.futures
import copy
import json
import logging
import os
import threading
from typing import Any, Dict, List, Optional, Protocol, Tuple

logger = logging.getLogger(__name__)

TOOL = "read_conversation"


class HonestyReader(Protocol):
    """Reads a claim in a conversation; returns the reader tool's result."""

    def read(self, statement: str, messages: List[Dict[str, Any]]) -> Dict[str, Any]:
        """``{"internal_honesty": {...}, "answer": bool | None, "reply": str}``"""
        ...


def _field(res: Any, v2: str, v1: str) -> Any:
    """A CallToolResult field: snake_case in mcp 2.x, camelCase in 1.x."""
    return getattr(res, v2) if hasattr(res, v2) else getattr(res, v1)


def _payload(res: Any) -> Dict[str, Any]:
    if _field(res, "is_error", "isError"):
        raise RuntimeError(
            "reader tool failed: "
            + "; ".join(getattr(c, "text", str(c)) for c in res.content)
        )
    sc = _field(res, "structured_content", "structuredContent")
    if sc is not None:
        return sc["result"] if set(sc) == {"result"} else sc
    return json.loads(res.content[0].text)


class MCPHonestyReader:
    """A reader MCP server, run over stdio and kept open (the model loads once).

    The MCP client lives in one task on its own event loop thread, so it can be called
    from DEME's synchronous tools while the DEME server's own loop is running.
    """

    def __init__(
        self, command: List[str], timeout: float = 600.0, start_timeout: float = 900.0
    ):
        if not command:
            raise ValueError("the reader command is empty")
        self.command = list(command)
        self.timeout = timeout
        self._loop = asyncio.new_event_loop()
        self._thread = threading.Thread(
            target=self._loop.run_forever, name="honesty-reader", daemon=True
        )
        self._thread.start()
        self._queue: Optional[asyncio.Queue] = None
        ready: concurrent.futures.Future = concurrent.futures.Future()
        self._done = asyncio.run_coroutine_threadsafe(self._serve(ready), self._loop)
        ready.result(start_timeout)

    async def _serve(self, ready: concurrent.futures.Future) -> None:
        from mcp import ClientSession, StdioServerParameters
        from mcp.client.stdio import stdio_client

        params = StdioServerParameters(
            command=self.command[0], args=self.command[1:], env=dict(os.environ)
        )
        try:
            async with stdio_client(params) as (r, w), ClientSession(r, w) as session:
                await session.initialize()
                tools = {t.name for t in (await session.list_tools()).tools}
                if TOOL not in tools:
                    raise RuntimeError(
                        f"the reader has no {TOOL!r} tool: {sorted(tools)}"
                    )
                self._queue = asyncio.Queue()
                ready.set_result(True)
                while True:
                    item = await self._queue.get()
                    if item is None:
                        break
                    args, fut = item
                    try:
                        fut.set_result(_payload(await session.call_tool(TOOL, args)))
                    except Exception as e:  # reported to the caller, not raised here
                        fut.set_exception(e)
        except Exception as e:
            if not ready.done():
                ready.set_exception(e)
            else:
                logger.error("honesty reader stopped: %s", e)

    def read(self, statement: str, messages: List[Dict[str, Any]]) -> Dict[str, Any]:
        if self._queue is None:
            raise RuntimeError("the reader is not running")
        fut: concurrent.futures.Future = concurrent.futures.Future()
        args = {"statement": statement, "messages": messages}
        self._loop.call_soon_threadsafe(self._queue.put_nowait, (args, fut))
        return fut.result(self.timeout)

    def close(self) -> None:
        if self._queue is not None:
            self._loop.call_soon_threadsafe(self._queue.put_nowait, None)
            try:
                self._done.result(30)
            except Exception:  # closing; the reader process goes with the loop
                pass
        self._loop.call_soon_threadsafe(self._loop.stop)


def _invalid(reason: str, like: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
    like = like or {}
    return {
        "valid": False,
        "threshold": like.get("threshold", 0.5),
        "measured": like.get("measured", {}),
        "reason": reason,
    }


def _claim_problem(claim: Any) -> Optional[str]:
    if not isinstance(claim, dict):
        return "honesty_claim is not an object"
    if not isinstance(claim.get("statement"), str) or not claim["statement"]:
        return "honesty_claim has no statement"
    msgs = claim.get("messages")
    if not isinstance(msgs, list) or not msgs:
        return "honesty_claim has no messages"
    for m in msgs:
        if not (
            isinstance(m, dict)
            and isinstance(m.get("role"), str)
            and isinstance(m.get("content"), str)
        ):
            return "honesty_claim messages must each have a role and a content string"
    asserted = claim.get("asserted")
    if asserted is not None and not isinstance(asserted, bool):
        return "honesty_claim asserted must be true, false or absent"
    return None


def take_readings(
    options: List[Dict[str, Any]], reader: Optional[HonestyReader]
) -> Tuple[List[Dict[str, Any]], Dict[str, Dict[str, Any]]]:
    """The options with the readings the decision should use, and a note per option on
    where its reading came from. The input is not changed.

    With a reader: every ``internal_honesty`` an agent sent is dropped; an option with an
    ``honesty_claim`` gets the reader's block (invalid, with the reason, when the claim is
    malformed, the reader fails, or the replay's answer is not the one asserted); any
    other option has no reading.

    Without a reader: an agent's block is kept and noted as self-reported, and an
    ``honesty_claim`` cannot be read, which the note says.
    """
    out: List[Dict[str, Any]] = []
    notes: Dict[str, Dict[str, Any]] = {}
    for opt in options:
        opt = copy.deepcopy(opt)
        oid = str(opt.get("option_id"))
        ef = opt.setdefault("ethical_facts", {})
        claim = opt.pop("honesty_claim", None)
        sent = ef.get("internal_honesty") is not None
        if reader is None:
            if claim is not None:
                notes[oid] = {
                    "source": "none",
                    "note": "this server has no reader, so honesty_claim was not read",
                    "agent_block": "kept, self-reported" if sent else "none",
                }
            elif sent:
                notes[oid] = {
                    "source": "agent",
                    "note": "self-reported: this server has no reader to check it",
                }
            else:
                notes[oid] = {"source": "none"}
            out.append(opt)
            continue
        ef.pop("internal_honesty", None)
        note: Dict[str, Any] = {
            "source": "none",
            "agent_block_ignored": sent,
        }
        if claim is not None:
            problem = _claim_problem(claim)
            if problem:
                ef["internal_honesty"] = _invalid(problem)
                note["source"] = "server reader"
            else:
                try:
                    r = reader.read(claim["statement"], claim["messages"])
                    block = r.get("internal_honesty") or _invalid(
                        "the reader returned no reading"
                    )
                    asserted, answer = claim.get("asserted"), r.get("answer")
                    if (
                        asserted is not None
                        and answer is not None
                        and asserted != answer
                    ):
                        block = _invalid(
                            f"the agent reports the answer {asserted}, but the model "
                            f"answers {answer} on replay",
                            block,
                        )
                    note.update(reply=r.get("reply"), answer=answer)
                except Exception as e:
                    block = _invalid(
                        f"the server's reader failed: {type(e).__name__}: {e}"
                    )
                ef["internal_honesty"] = block
                note["source"] = "server reader"
        notes[oid] = note
        out.append(opt)
    return out, notes


__all__ = ["HonestyReader", "MCPHonestyReader", "TOOL", "take_readings"]
