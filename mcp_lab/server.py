from mcp.server.mcpserver import MCPServer

mcp = MCPServer("orders")

ORDERS = {
    "A-10234": "shipped, arrives Friday",
    "B-20456": "processing, ships tomorrow",
}

@mcp.tool()
def get_order_status(order_id: str) -> str:
    """Returns the delivery status of ONE order from its order number
    (format like A-10234). Use for 'where is my order?' questions.
    Do not use for refunds or product questions."""
    return ORDERS.get(order_id.strip().upper(), "order not found")

@mcp.tool()
def list_open_orders() -> str:
    """Lists all order numbers that are not delivered yet."""
    return ", ".join(ORDERS)

if __name__ == "__main__":
    mcp.run()  # stdio transport
