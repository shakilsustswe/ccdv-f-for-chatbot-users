# Offline check: starts server.py over stdio like a host would, lists tools, calls one.
import asyncio, sys, os
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

HERE = os.path.dirname(os.path.abspath(__file__))

async def main():
    params = StdioServerParameters(command=sys.executable, args=[os.path.join(HERE, "server.py")], env=dict(os.environ))
    async with stdio_client(params) as (r, w):
        async with ClientSession(r, w) as s:
            await s.initialize()
            tools = await s.list_tools()
            print("TOOLS:", [t.name for t in tools.tools])
            res = await s.call_tool("get_order_status", {"order_id": "A-10234"})
            print("RESULT:", res.content[0].text)
            res = await s.call_tool("get_order_status", {"order_id": "Z-999"})
            print("RESULT:", res.content[0].text)

asyncio.run(main())
