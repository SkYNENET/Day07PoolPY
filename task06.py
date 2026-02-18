import json
import sqlite3

def insert_prizes(json_file: str, db_name: str) -> None:
    with open(json_file) as f:
        data = json.load(f)
    conn = sqlite3.connect(db_name)
    for laureate in data["laureates"]:
        name = (laureate.get("firstname", "") + " " + laureate.get("surname", "")).strip()
        laureate_id = conn.execute("SELECT id FROM laureate WHERE name = ?", (name,)).fetchone()
        if not laureate_id:
            continue
        laureate_id = laureate_id[0]
        for prize in laureate.get("prizes", []):
            category_id = conn.execute("SELECT id FROM category WHERE name = ?", (prize["category"],)).fetchone()
            category_id = category_id[0] if category_id else None
            affiliation_id = None
            affiliations = prize.get("affiliations", [])
            if affiliations and affiliations[0].get("country"):
                country = affiliations[0]["country"]
                row = conn.execute("SELECT id FROM country WHERE name = ?", (country,)).fetchone()
                if not row:
                    conn.execute("INSERT INTO country (code, name) VALUES (NULL, ?)", (country,))
                    row = conn.execute("SELECT id FROM country WHERE name = ?", (country,)).fetchone()
                affiliation_id = row[0]
            conn.execute(
                "INSERT INTO prize (laureate_id, category_id, year, affiliation_id) VALUES (?, ?, ?, ?)",
                (laureate_id, category_id, int(prize["year"]), affiliation_id)
            )

    conn.commit()
    conn.close()