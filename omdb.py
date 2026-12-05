# Модуль для роботи з OMDb. Тут НЕМАЄ нічого про Telegram.
import os
import requests
from dotenv import load_dotenv

load_dotenv()
API_KEY = os.getenv("APIKEY")
BASE_URL = "http://www.omdbapi.com/"


def search_movies(title):
    """Шукає фільми за назвою.
    Повертає: список фільмів / [] якщо нічого не знайшли / None якщо помилка."""

    params = {"apikey": API_KEY, "s": title, "type": "movie"}
    try:
        response = requests.get(BASE_URL,params,timeout=10)
        if response.status_code == 200:
            data = response.json()
            if data["Response"]:
                    return data["Search"]

            return []

        else:
            return []

    except (requests.RequestException,ValueError):
        return None

    # TODO Завдання 1: зробити запит, перевірити data["Response"], повернути data["Search"]
    # TODO Завдання 2: timeout=10 і try / except requests.RequestException


def get_movie(imdb_id):
    params = {"apikey": API_KEY,"i":imdb_id, "plot":"short"}
    try:
       response = requests.get(BASE_URL,params,timeout=10)
       if response.status_code == 200:
           data = response.json()
           return data["Plot"]

    except(requests.RequestException,ValueError):
        return None
    """Повертає словник з деталями фільму або None."""
    # TODO Завдання 3: параметри "i" і "plot": "short"


# Цей шматок працює, тільки якщо запустити САМЕ цей файл: python omdb.py
if __name__ == "__main__":
    print(search_movies("Matrix"))
    print(get_movie('tt0133093'))
