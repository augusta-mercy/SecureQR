import json
import os
from datetime import datetime

FILE_PATH = "data/history.json"


def save_history(message, qr_image):

    if not os.path.exists(FILE_PATH):
        with open(FILE_PATH, "w") as file:
            json.dump([], file)

    with open(FILE_PATH, "r") as file:
        history = json.load(file)

    history.append({
        "date": datetime.now().strftime("%d-%m-%Y %H:%M:%S"),
        "message": message,
        "qr": qr_image
    })

    with open(FILE_PATH, "w") as file:
        json.dump(history, file, indent=4)


def get_history():

    if not os.path.exists(FILE_PATH):
        return []

    with open(FILE_PATH, "r") as file:
        return json.load(file)


def delete_history(index):

    history = get_history()

    if 0 <= index < len(history):

        history.pop(index)

        with open(FILE_PATH, "w") as file:
            json.dump(history, file, indent=4)