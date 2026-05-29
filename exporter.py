import csv
import json
import os


EXPORT_FOLDER = "exports"


def ensure_export_folder():
    if not os.path.exists(EXPORT_FOLDER):
        os.makedirs(EXPORT_FOLDER)


def export_to_csv(history, filename="history.csv"):
    ensure_export_folder()

    path = os.path.join(EXPORT_FOLDER, filename)

    with open(path, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=[
                "crop",
                "area",
                "temperature",
                "humidity",
                "result"
            ]
        )

        writer.writeheader()

        for row in history:
            writer.writerow(row)

    return path


def export_to_json(history, filename="history.json"):
    ensure_export_folder()

    path = os.path.join(EXPORT_FOLDER, filename)

    with open(path, "w", encoding="utf-8") as file:
        json.dump(history, file, ensure_ascii=False, indent=4)

    return path