import csv
import json
import os

def load_config():
    with open("config.json", "r", encoding="utf-8") as file:
        return json.load(file)

def read_csv(path):
    if not os.path.exists(path):
        return []

    with open(path, newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        return list(reader)


def write_csv(path, data, fields):
        with open(path, "w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=fields)
            writer.writeheader()
            writer.writerows(data)
            
