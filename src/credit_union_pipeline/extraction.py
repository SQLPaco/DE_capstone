import json
import csv
from pathlib import Path as path

def read_json():
    with path.open("r", encoding="utf-8") as file: ## Opens a file
        load = json.load(file) ## Loads a json file
        return(load)

def read_csv(path):
    with path.open("r", encoding="utf-8") as file: ## Opens csv
        reader = csv.DictReader(file)
        collect = []
        for row in reader:
           collect.append(row)
    return(collect)
