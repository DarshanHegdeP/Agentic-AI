print("WEATHER SERVER SCRIPT STARTED")

from mcp.server.fastmcp import FastMCP

mcp=FastMCP("Weather")

@mcp.tool()
async def get_weather(location:str)->str:
    """Get weather location"""
    return "It's always raining in London"


if __name__=="__main__":
    mcp.run(transport="streamable-http")