import sqlite3

def create_database(db_path: str) -> None:
    con = sqlite3.connect(db_path)
    cur = con.cursor()
    cur.executescript("""
        CREATE TABLE IF NOT EXISTS category (
            id INTEGER PRIMARY KEY,
            name VARCHAR NOT NULL
        );

        CREATE TABLE IF NOT EXISTS country (
            id INTEGER PRIMARY KEY,
            code VARCHAR,
            name VARCHAR
        );

        CREATE TABLE IF NOT EXISTS laureate (
            id INTEGER PRIMARY KEY,
            name VARCHAR,
            gender VARCHAR,
            born DATE,
            died DATE,
            bornCountry_id INTEGER,
            diedCountry_id INTEGER,
            FOREIGN KEY (bornCountry_id) REFERENCES country(id),
            FOREIGN KEY (diedCountry_id) REFERENCES country(id)
        );

        CREATE TABLE IF NOT EXISTS prize (
            id INTEGER PRIMARY KEY,
            laureate_id INTEGER,
            category_id INTEGER,
            motivation VARCHAR,
            year INTEGER,
            affiliation_id INTEGER,
            FOREIGN KEY (laureate_id) REFERENCES laureate(id),
            FOREIGN KEY (category_id) REFERENCES category(id)
        );
    """)
    con.commit()
    con.close()