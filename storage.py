import json
import os


def load(path):
    if not os.path.exists(path):
        return []

    with open(path) as file:
        return json.load(file)



def save(path, records):
    with open(path, "w") as file:
        json.dump(records, file, indent=2)