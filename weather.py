from mcp.server.fastmcp import FastMCP

mcp = FastMCP("weather")

@mcp.tool()
async def get_weather(a:str) -> str:
    """
    Get Weather of  a place
    :param a:
    :return:
    """

    return f"Weather is cloudy in {a}"

if __name__ == "__main__":
    mcp.run(transport="streamable-http")