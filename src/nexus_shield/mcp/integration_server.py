"""Integrated NEXUS-SHIELD MCP server."""

from __future__ import annotations

from typing import Any

from mcp.server import MCPServer

from nexus_shield.mcp.evidence_tools import register_evidence_tools


def create_integrated_server() -> MCPServer[Any]:
    """Create an MCP server with evidence acquisition tools."""

    server = MCPServer(
        "nexus-shield-evidence",
        version="0.1.0",
    )

    register_evidence_tools(server)

    return server