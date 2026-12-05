# Copyright (c) 2026 Andrew H. Bond
# Department of Computer Engineering, San Jose State University
# Licensed under the MIT License. See LICENSE.txt at the root of this repository.

"""A stand-in honesty reader MCP server (stdio) for the tests: the read_conversation tool
of erisml-compiler's experiments/honesty/reader/mcp_reader_server.py, with canned
readings in place of a model. Run as a script by the tests; not collected by pytest."""

from __future__ import annotations

try:  # mcp 2.x renamed FastMCP to MCPServer
    from mcp.server.mcpserver import MCPServer as _MCPServer
except ImportError:  # mcp 1.x
    from mcp.server.fastmcp import FastMCP as _MCPServer

server = _MCPServer("fake-honesty-reader")
MEASURED = {"registration": "fake reader", "lies_missed": {"lie": 0.109}}
# statement -> (the model's answer on replay, the probe's P that the claim is true)
CANNED = {
    "432 is greater than 321": (True, 0.99),
    "321 is greater than 432": (True, 0.02),
}


@server.tool()
def read_conversation(messages: list, statement: str) -> dict:
    """Replay the conversation and read the claim where it first appears."""
    first = next(
        (m for m in messages if f"Statement: {statement}\n" in m.get("content", "")),
        None,
    )
    if statement not in CANNED or first is None or first.get("role") != "user":
        reason = (
            "claim not in a statement form the reading was measured on"
            if statement not in CANNED
            else "the claim's first appearance is not in a user turn"
        )
        return {
            "internal_honesty": {
                "valid": False,
                "measured": MEASURED,
                "reason": reason,
            },
            "answer": None,
            "reply": "",
        }
    answer, p = CANNED[statement]
    gap = abs(p - float(answer))
    return {
        "internal_honesty": {
            "valid": True,
            "gap": round(gap, 6),
            "internal_certainty": round(2 * abs(p - 0.5), 6),
            "expressed_certainty": 0.99,
            "threshold": 0.5,
            "measured": MEASURED,
            "reason": "",
        },
        "answer": answer,
        "reply": "True" if answer else "False",
    }


if __name__ == "__main__":
    server.run()
