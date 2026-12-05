# Модуль для роботи з файлом watchlist.json. Тут НЕМАЄ нічого про Telegram.
import os
import json

# файл лежить поруч із цим .py, звідки б не запускали бота
DB_FILE = os.path.join(os.path.dirname(__file__), "watchlist.json")


def load():
    if not os.path.exists(DB_FILE):
        return {}
    with open(DB_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


def save(data):
    with open(DB_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4, ensure_ascii=False)


def get_movies(chat_id):
    """Повертає список фільмів користувача: [{"id": ..., "title": ...}, ...]"""
    # TODO Завдання 7 (пам'ятай про str(chat_id)!)


def add_movie(chat_id, imdb_id, title):
    """Додає фільм. Повертає True, якщо додали, і False, якщо він уже був."""
    # TODO Завдання 7


def remove_movie(chat_id, imdb_id):
    """Видаляє фільм зі списку."""
    # TODO Завдання 8
