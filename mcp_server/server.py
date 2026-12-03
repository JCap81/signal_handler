from mcp.server.mcpserver import MCPServer

from core import parts

mcp = MCPServer("Signal Handler Parts")

@mcp.tool()
def get_part(part_no: str) -> dict:
    """Get one part by its part number, e.g. 'NC-1008'.

    Returns the full part record. Raises an error if the part number does not exist.
    """
    part = parts.get_part(part_no)
    if part is None:
        raise ValueError(f"Part {part_no} not found")
    return part


@mcp.tool()
def list_parts(offset: int | None = None, limit: int | None = None) -> dict:
    """List parts one page at a time.

    offset is the row to start from (default 0). limit is the number of rows
    to return (default and maximum are set by the server, so you may get fewer
    than requested).

    Returns items, has_more, and next_offset. If has_more is true, call again
    with offset=next_offset to get the next page.
    """
    return parts.list_parts(offset=offset, limit=limit)  # raises ValueError on bad input


@mcp.tool()
def search_parts(product: str) -> dict:
    """Find a part by its exact product name, e.g. 'Relay board, large'.

    Currently matches the full name only (not partial text) and returns at
    most one match. Returns items (empty if nothing matched), has_more, and
    next_offset. To browse instead of search, use list_parts.
    """
    # temporary: core search_parts returns one exact match or None for now
    part = parts.search_parts(product)
    items = [part] if part is not None else []
    return {"items": items, "has_more": False, "next_offset": None}

@mcp.tool()
def total_number_of_parts() -> dict:
    """ Get the total number of available parts in the inventory.

    It will return a single integer telling how many parts are available
    inside the database.
    """
    number = parts.count_total_parts()
    return {"total_number": number}

@mcp.prompt()
def investigate_part(part_no: str) -> str:
    """Generate a standard investigation report for a specific part."""
    return f"""
    Please investigate part number {part_no}.
    1. Use the get_part tool to find its current stock level.
    2. If the stock is below 1000, flag it as a CRITICAL shortage.
    3. If the stock is above 5000, note that we have a surplus.
    Please summarize your findings in a short, professional paragraph.
    """

if __name__ == "__main__":
    #if you want to test locally with Claude agent connected to it.
    #mcp dev .\mcp_server\server.py    
    #mcp.run()
    
    # python.exe .\mcp_server\http_server.py
    mcp.run(transport="streamable-http", port=8000)