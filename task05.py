import json
import sqlite3

def insert_laureates(json_file: str, db_name: str) -> None:
    with open(json_file) as f:
        data = json.load(f)
    conn = sqlite3.connect(db_name)
    for laureate in data["laureates"]:
        name = (laureate.get("firstname", "") + " " + laureate.get("surname", "")).strip()
        gender = laureate.get("gender")
        born = laureate.get("born") or None
        died = laureate.get("died") or None
        born_country_id = None
        died_country_id = None
        if laureate.get("bornCountry"):
            row = conn.execute("SELECT id FROM country WHERE name = ?", (laureate["bornCountry"],)).fetchone()
            if row:
                born_country_id = row[0]
        if laureate.get("diedCountry"):
            row = conn.execute("SELECT id FROM country WHERE name = ?", (laureate["diedCountry"],)).fetchone()
            if row:
                died_country_id = row[0]
        conn.execute(
            "INSERT INTO laureate (name, gender, born, died, bornCountry_id, diedCountry_id) VALUES (?, ?, ?, ?, ?, ?)",
            (name, gender, born, died, born_country_id, died_country_id)
        )
    conn.commit()
    conn.close()