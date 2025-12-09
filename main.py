from mcp.server.fastmcp import FastMCP

mcp = FastMCP(name="SayHello")

"""say hello to a person"""
@mcp.tool()
def say_hello(name):
    return f"Hello to {name}!"


if __name__ == "__main__":
    mcp.run(transport="stdio")
