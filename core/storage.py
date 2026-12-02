import json

from .config import DATA_DIR


# utility function
def openFile(fileName):
    with open(DATA_DIR / fileName,"r",encoding="utf-8") as f:
        data = json.load(f)
        return data