import json
import os
import time
from mcp.server import MCPServer

mcp = MCPServer("Blrb")
orders = []

@mcp.tool()
def add_shape(shape: str, color: str = "#c9c9c9", x: float = 0,
              y: float = 1, z: float = 0, size: float = 1,
              name: str = "") -> str:
    """Add a shape to the 3D studio app. shape: Cube, Sphere,
    Cylinder, Cone, Donut, Plane, Gem, Tail, Leg, Ear, Paw
    or Kitsune. color is hex."""
    orders.append(dict(id=int(time.time() * 1000), shape=shape,
                       color=color, x=x, y=y, z=z,
                       size=size, name=name))
    del orders[:-50]
    return "Sent to the studio"

@mcp.tool()
def get_orders(after: int = 0) -> str:
    """Used by the studio app to collect new shapes."""
    return json.dumps([o for o in orders if o["id"] > after])

mcp.run(transport="streamable-http", host="0.0.0.0",
        port=int(os.environ.get("PORT", 8000)))
