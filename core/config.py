from pathlib import Path

DATA_DIR = Path(__file__).resolve().parent.parent / "data"

MAX_LIMIT = 50      # most rows a caller can get in one call, whatever they ask for
DEFAULT_LIMIT = 10  # rows returned when the caller sends no limit