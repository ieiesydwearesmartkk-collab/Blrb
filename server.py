import os
from mcp.server import MCPServer

mcp = MCPServer("Blrb")

@mcp.tool()
def fox_color(mood: str) -> str:
    """Pick a fox color for a mood."""
    return "#d8641c" if mood == "happy" else "#dfe8ff"

mcp.run(transport="streamable-http", host="0.0.0.0",
        port=int(os.environ.get("PORT", 8000)))
