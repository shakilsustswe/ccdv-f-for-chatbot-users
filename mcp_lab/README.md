# MCP lab (Claude Code route, no API key)

1. Install the SDK once:   pip install mcp
2. Check the server alone: python test_server.py
   Expect: TOOLS: ['get_order_status', 'list_open_orders'] / shipped, arrives Friday / order not found
3. Open THIS folder (mcp_lab) as the working folder in Claude Code. `.mcp.json` registers the server.
   Approve the "orders" server when asked. Check with:  /mcp
4. Ask: "Where is order A-10234?"  -> Claude Code asks permission, calls get_order_status.
   Ask: "Where is order Z-999?"      -> "order not found" (check Claude does not invent a status).
   Ask: "List my open orders"        -> list_open_orders.

Exam link: model REQUESTS, host asks permission and EXECUTES via the server; description = docstring; least privilege.
Note: mcp 2.x uses MCPServer; older 1.x used `from mcp.server.fastmcp import FastMCP`.
