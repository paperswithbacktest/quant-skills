"""Integration check with the official MCP stdio client and a temporary ledger."""
import asyncio
import json
from pathlib import Path
import sys
import tempfile

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


async def call(client, name, **args):
    result = await client.call_tool(name, args)
    if result.isError:
        raise AssertionError(result.content)
    if result.structuredContent is not None:
        return result.structuredContent
    return json.loads(result.content[0].text)


async def main():
    with tempfile.TemporaryDirectory() as folder:
        database = str(Path(folder) / "workflow.sqlite")
        server = Path(__file__).with_name("server.py")
        config = StdioServerParameters(command=sys.executable, args=[str(server), "--db", database])
        async with stdio_client(config) as (read, write):
            async with ClientSession(read, write) as client:
                await client.initialize()
                available = {tool.name for tool in (await client.list_tools()).tools}
                assert available == {"workflow_start", "workflow_status", "workflow_record", "workflow_revise"}
                state = await call(client, "workflow_start", workflow_id="sample", goal="ETF rotation in paper mode")
                assert state["stage"] == "idea" and state["can_submit_live"] is False
                for event, key in enumerate(("hypothesis", "metric", "availability", "rights")):
                    arguments = dict(workflow_id="sample", event_id=f"proof-{event}", revision=state["revision"],
                                     key=key, artifact=f"run/{key}.json", sha256="d" * 64)
                    state = await call(client, "workflow_record", **arguments)
                    assert (await call(client, "workflow_record", **arguments))["revision"] == state["revision"]
                assert state["stage"] == "strategy"
        async with stdio_client(config) as (read, write):
            async with ClientSession(read, write) as client:
                await client.initialize()
                stored = await call(client, "workflow_status", workflow_id="sample")
                assert stored["stage"] == "strategy" and stored["revision"] == 4
                revised = await call(client, "workflow_revise", workflow_id="sample", event_id="vintage-2",
                                     revision=stored["revision"], stage="data", reason="New availability table")
                assert revised["stage"] == "data" and set(revised["evidence"]) == {"hypothesis", "metric"}
    print("MCP stdio: four tools, persistent resume, retry and evidence invalidation verified")


if __name__ == "__main__":
    asyncio.run(main())
