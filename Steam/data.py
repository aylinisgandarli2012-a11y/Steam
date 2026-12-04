import json
import os
from game import Game

USERS_FILE = "users.json"
GAMES_FILE = "games.json"


def load_users():
    if os.path.exists(USERS_FILE):
        try:
            with open(USERS_FILE, "r", encoding="utf-8") as file:
                return json.load(file)
        except Exception:
            pass

    return {
        "sama": {
            "password": "teacher2017",
            "role": "admin",
            "balance": 0.0,
            "my_games": []
        },
        "nuray": {
            "password": "nuray123",
            "role": "user",
            "balance": 50.0,
            "my_games": []
        }
    }


def save_users(users_db):
    try:
        with open(USERS_FILE, "w", encoding="utf-8") as file:
            json.dump(users_db, file, ensure_ascii=False, indent=4)
    except Exception as e:
        print(f"Ошибка сохранения пользователей: {e}")


def load_games(library):
    if os.path.exists(GAMES_FILE):
        try:
            with open(GAMES_FILE, "r", encoding="utf-8") as file:
                data = json.load(file)
                for item in data:
                    library.add_game(Game(item["title"], item["price"]))
                return
        except Exception:
            pass

    library.add_game(Game("Counter Strike 2", 0.0))
    library.add_game(Game("Dead By Daylight", 25.0))
    library.add_game(Game("Mortal Kombat 11", 59.99))


def save_games(library):
    try:
        data = []
        for g in library.show_games():
            data.append({"title": g.title, "price": g.price})
        with open(GAMES_FILE, "w", encoding="utf-8") as file:
            json.dump(data, file, indent=4)
    except Exception as e:
        print(f"Ошибка сохранения игр: {e}")