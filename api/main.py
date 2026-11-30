from fastapi import FastAPI, HTTPException

from signal_handler.core.parts import get_part, list_parts, search_parts

app = FastAPI("Signal Handler Parts")

@app.get("/")
async def root():
    return {"message": "This is my signal handler application."}

@app.get("/parts")
def read_parts(q: str | None = None, offset: int | None = None, limit: int | None = None):
    if q is not None:
        # temporary: search_parts returns one exact match or None for now
        part = search_parts(q)
        items = [part] if part is not None else []
        return {"items": items, "has_more": False, "next_offset": None}

    try:
        return list_parts(offset=offset, limit=limit)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@app.get("/parts/{part_no}")
def read_part(part_no: str):
    part = get_part(part_no)
    if part is None:
        raise HTTPException(status_code=404, detail=f"Part {part_no} not found")
    return part