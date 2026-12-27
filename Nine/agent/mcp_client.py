from fastmcp import Client
from pathlib import Path

async def  connect():
    """connect to the MCP server"""

    client= Client(Path("server.py"))
    await client.__aenter__()
    print("Connected to MCP Server.")
    return client

async def disconnect(client):
    """Close The MCP connection"""
    await client.__aexit__(
        None,
        None,
        None
    )

async def discover_tools(client):
    """Retrieve all the tools from the server"""
    tools= await client.list_tools()
    return tools

async def execute_tool(client,tool_name,arguments=None):
    """Execute a tool."""
    if arguments is None:
        arguments={}
    results =await client.call_tool(tool_name,arguments)    
    return results   