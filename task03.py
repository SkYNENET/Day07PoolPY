import sqlite3
import json

def insert_categories(json_file: str, db_name: str) -> None:
    with open(json_file, 'r') as file:
        data = json.load(file)
    categories = set()
    for laureate in data["laureates"]:
        for prize in laureate["prizes"]:
            categories.add(prize["category"])
    conn = sqlite3.connect(db_name)
    cursor = conn.cursor()
    for cat in categories:
        cursor.execute("INSERT OR IGNORE INTO category (name) VALUES (?)", (cat,))
    conn.commit()
    conn.close()