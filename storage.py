import os
import json

# файл лежить поруч із цим .py, звідки б не запускали бота
DB_FILE = os.path.join(os.path.dirname(__file__), "watchlist.json")



def load():
    if not os.path.exists(DB_FILE):
        return {}
    try:
        with open(DB_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except json.JSONDecodeError:
        return {}


def save(data):
    with open(DB_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4, ensure_ascii=False)


def get_movies(chat_id):
    """Повертає список фільмів користувача: [{"id": ..., "title": ...}, ...]"""
    # TODO Завдання 7 (пам'ятай про str(chat_id)!)
    key =str(chat_id)
    data =load()
    if key not in data:
        return None

    return data[key]


def add_movie(chat_id, imdb_id, title):
    """Додає фільм. Повертає True, якщо додали, і False, якщо він уже був."""
    data = load()
    key = str(chat_id)
    # перевіряємо чи ІСНУЄ такий КОРИСТУВАЧ в базі даних (чи є такий ключ у словнику)
    if key not in data:
        data[key] = []
    # якщо такий фільм вже є в базі то повертаємо false
    for i in data[key]:
        if i["id"] == imdb_id:
            return False

    # якщо нема:
    if key in data:
        data[key].append({"id":imdb_id, "title": title})
        save(data)
    return True


def remove_movie(chat_id, imdb_id):
    data = load()
    key = chat_id
    movies = data[key]
    if key not in data:
        return False
    else:
        for movie in movies:
            if movie["id"] == imdb_id:
                movies.remove(movie)
                save(data)

    

    return movies

    """Видаляє фільм зі списку."""
    # TODO Завдання 8



if __name__ == "__main__":
    print(get_movies("6160126635"))
    print(remove_movie("6160126635","tt0133093"))