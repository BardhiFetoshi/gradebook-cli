import json
import os

DATA_FILE = 'data/gradebook.json'


def load_data():
    if not os.path.exists(DATA_FILE):
        return {
            "students": [],
            "courses": [],
            "enrollments": []
        }

    try:
        with open(DATA_FILE, "r") as file:
            data = json.load(file)
            return data
    except json.JSONDecodeError:
        print("Error: Could not read JSON file. Starting with empty data.")
        return {
            "students": [],
            "courses": [],
            "enrollments": []
        }


def save_data(data):
    os.makedirs(os.path.dirname(DATA_FILE), exist_ok=True)
    with open(DATA_FILE, "w") as file:
        json.dump(data, file, indent=4)
