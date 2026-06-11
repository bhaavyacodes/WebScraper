import json
import csv

def save_json(data):

    with open(
        "output.json",
        "w",
        encoding="utf-8"
    ) as file:

        json.dump(
            data,
            file,
            indent=4,
            ensure_ascii=False
        )
    print("JSON file created.")

def save_csv(data):

    with open(
        "output.csv",
        "w",
        newline="",
        encoding="utf-8"
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=[
                "title",
                "price",
                "availability"
            ]
        )

        writer.writeheader()

        writer.writerows(data)

    print("CSV file created.")