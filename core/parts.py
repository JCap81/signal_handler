from .config import DEFAULT_LIMIT, MAX_LIMIT
from .storage import openFile


# get each part by its number
def get_part(part_no):

    parts = openFile("parts.json")
    
    for part in parts:
        if (part["part_no"] == part_no):
            return part
    
    return None

# must add:
# What row to start from? (offset) Can be: None (offset=0) or a positive integer.
# How many number of rows? (limit) Can be: None=DEFAULT_LIMIT, or 1 or a positive integer.

# return next to the rows:
# next_offset = Integer
# has_more = Boolean

def list_parts(offset=None, limit=None):
    
    has_more = False
    next_offset = None

    if offset is None:
        offset = 0

    if limit is None:
        limit = DEFAULT_LIMIT

    if offset < 0:
        raise ValueError("offset must be 0 or more")

    if limit < 1:
        raise ValueError("limit must be 1 or more")

    limit = min(limit, MAX_LIMIT)

    parts = openFile("parts.json")

    how_long = len(parts)
    if how_long > offset+limit:
        has_more = True
        next_offset=offset+limit

    items = parts[offset:offset+limit]
    
    return {
        "items": items,
        "has_more": has_more,
        "next_offset": next_offset
    }

# could return multiple objects
# need logic to handle partial product names
# need logic to handle pagination
def search_parts(product):
    
    parts = openFile("parts.json")
    
    for part in parts:
        if (part["product"] == product):
            return part

    return None

def count_total_parts():
    parts = openFile("parts.json")

    return len(parts)

if __name__ == "__main__":
    print(get_part("NC-1008"))  # true, Connector housing
    print(get_part("NC-1777"))  # false
    print(search_parts("Relay board, large"))   # true, NC-1023
    print(search_parts("lulu lemon"))   # false
    print(list_parts(3,2))  # true, NC-1004 - NC-1005
    print(count_total_parts()) # should list 415 in total