# fetch-and-insert.py
import requests
import sqlite3

DB_PATH = "poke.db"
# POKE_API_URL = "https://pokeapi.co/api/v2/pokemon?limit=150&offset=0"
POKE_API_URL = "https://pokeapi.co/api/v2/pokemon?limit=1&offset=150"

def fetch_pokemon_list():
    print("Fetching list of first 150 Pokémon...")
    response = requests.get(POKE_API_URL)
    response.raise_for_status()
    return response.json()["results"]

def extract_stats(pokemon_data):
    stats = {stat['stat']['name']: stat['base_stat'] for stat in pokemon_data['stats']}
    return {
        "hp": stats.get("hp", 0),
        "attack": stats.get("attack", 0),
        "defense": stats.get("defense", 0),
        "speed": stats.get("speed", 0)
    }

def insert_pokemon(cur, id, name, stats):
    try:
        cur.execute(
            "INSERT INTO pokemons (id, name, hp, attack, defense, speed) VALUES (?, ?, ?, ?, ?, ?)",
            (id, name, stats["hp"], stats["attack"], stats["defense"], stats["speed"])
        )
        print(f"Inserted {name}")
    except sqlite3.IntegrityError:
        print(f"{name} already exists in the database.")

def main():
    pokemon_list = fetch_pokemon_list()

    con = sqlite3.connect(DB_PATH)
    cur = con.cursor()

    for pokemon in pokemon_list:
        try:
            print(f"Fetching data for {pokemon['name']}...")
            resp = requests.get(pokemon["url"])
            resp.raise_for_status()
            data = resp.json()
            stats = extract_stats(data)
            insert_pokemon(cur, data["id"], pokemon["name"], stats)
        except Exception as e:
            print(f"Error processing {pokemon['name']}: {e}")

    con.commit()
    con.close()
    print("Done.")

if __name__ == "__main__":
    main()
