"""MCP integration package."""

from nexus_shield.mcp.client import McpClientAdapter
from nexus_shield.mcp.models import (
    ToolExecutionResult,
    ToolMetadata,
)
from nexus_shield.mcp.registry import ToolRegistry
from nexus_shield.mcp.server import get_mcp_server

__all__ = [
    "McpClientAdapter",
    "ToolExecutionResult",
    "ToolMetadata",
    "ToolRegistry",
    "get_mcp_server",
]
