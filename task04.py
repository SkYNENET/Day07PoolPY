import sqlite3
import json

def insert_countries(json_file: str, db_name: str) -> None:
    with open(json_file, encoding="utf-8") as f:
        data = json.load(f)
    countries = set()
    for laureate in data["laureates"]:
        if "bornCountryCode" in laureate and "bornCountry" in laureate:
            code = laureate["bornCountryCode"]
            name = laureate["bornCountry"]
            if code and name:
                countries.add((code, name))
        if "diedCountryCode" in laureate and "diedCountry" in laureate:
            code = laureate["diedCountryCode"]
            name = laureate["diedCountry"]
            if code and name:
                countries.add((code, name))
    if not countries:
        return
    conn = sqlite3.connect(db_name)
    cursor = conn.cursor()
    for code, name in countries:
        cursor.execute(
            "INSERT OR IGNORE INTO country (code, name) VALUES (?, ?)",
            (code, name)
        )
    conn.commit()
    conn.close()