import json
from config import DATA_DIR

#data_folder = "data"

# utility function
def openFile(fileName):
    try:
        with open(DATA_DIR+"/"+fileName,"r",encoding="utf-8") as f:
            data = json.load(f)
            print("succest opening: "+fileName)
            return data
    except ValueError as e:
        print("Error: ", e)

def get_part(part_no):
    return empty

#must add rows_per_page and max_rows
def list_parts():
    return empty

def search_parts(product):
    return empty