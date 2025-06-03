# init-db.py
import sqlite3

# Connect to the SQLite database
con = sqlite3.connect("poke.db")
cur = con.cursor()

# Attempt to create the table, handle if it already exists
try:
    cur.execute("""
        CREATE TABLE pokemons (
          id INTEGER PRIMARY KEY,
          name TEXT UNIQUE,
          hp INTEGER,
          attack INTEGER,
          defense INTEGER,
          speed INTEGER
        )
    """)
    print("Table 'pokemons' created successfully.")
except sqlite3.OperationalError as e:
    if "already exists" in str(e):
        print("Table 'pokemons' already exists.")
    else:
        raise

con.commit()
con.close()
