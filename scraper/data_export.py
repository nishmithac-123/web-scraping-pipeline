import csv
import json
from pathlib import Path


def save_to_csv(books):
    """Save extracted books into a CSV file."""

    file_path = Path("data/books.csv")

    file_path.parent.mkdir(parents=True, exist_ok=True)

    with file_path.open("w", newline="", encoding="utf-8-sig") as file:
        fieldnames = ["title", "price", "availability", "rating"]

        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(books)

    print(f"CSV file saved successfully: {file_path}")


def save_to_json(books):
    """Save extracted books into a JSON file."""

    file_path = Path("data/books.json")

    file_path.parent.mkdir(parents=True, exist_ok=True)

    with file_path.open("w", encoding="utf-8") as file:
        json.dump(books, file, indent=4, ensure_ascii=False)

    print(f"JSON file saved successfully: {file_path}")