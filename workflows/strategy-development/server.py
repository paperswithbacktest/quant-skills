"""Opt-in local stdio server. Tools record evidence and never execute orders."""
import argparse
import os
from pathlib import Path

from mcp.server.fastmcp import FastMCP

from state import Workflow


def serve(database):
    workflow = Workflow(database)
    mcp = FastMCP("pwb-strategy-workflow")

    @mcp.tool()
    def workflow_start(workflow_id: str, goal: str) -> dict:
        """Create or resume a named local research workflow with the given goal."""
        return workflow.start(workflow_id, goal)

    @mcp.tool()
    def workflow_status(workflow_id: str) -> dict:
        """Get the first open phase, evidence still needed and the next action."""
        return workflow.status(workflow_id)

    @mcp.tool()
    def workflow_record(workflow_id: str, event_id: str, revision: int,
                        key: str, artifact: str, sha256: str) -> dict:
        """Record a repository-relative evidence pointer for the active phase."""
        return workflow.record(workflow_id, event_id, revision, key, artifact, sha256)

    @mcp.tool()
    def workflow_revise(workflow_id: str, event_id: str, revision: int, stage: str, reason: str) -> dict:
        """Reopen a changed phase and its dependents while retaining event history."""
        return workflow.revise(workflow_id, event_id, revision, stage, reason)

    mcp.run(transport="stdio")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--db", type=Path, required=True)
    os.umask(0o077)
    serve(parser.parse_args().db)
