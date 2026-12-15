from fastmcp import FastMCP

# Create a FastMCP Server with HTTP Streaming support
mcp = FastMCP("My MCP Server")

# This is a simple tool that greets a user by name.
@mcp.tool
def greet(name: str)-> str:
    """Greet a user by name."""
    return f"Hello, {name}!"

if __name__ == "__main__":
    mcp.run(transport="http",port=8000)