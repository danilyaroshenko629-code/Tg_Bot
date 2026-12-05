import os
import telebot
from telebot import types
from dotenv import load_dotenv

import omdb       # наш файл omdb.py
import storage    # наш файл storage.py

load_dotenv()
bot = telebot.TeleBot(os.getenv("BOT_TOKEN"))


@bot.message_handler(commands=["start"])
def start(message):
    bot.send_message(
        message.chat.id,
        "🎬 Я кіно-бот!\n/search — знайти фільм\n/list — мій список «Хочу подивитись»",
    )


# TODO Завдання 4: команда /search + register_next_step_handler


def show_results(chat_id, title):
    """Шукає фільми і надсилає inline-кнопки з результатами."""
    # TODO Завдання 4: send_chat_action, omdb.search_movies, кнопки "movie_" + imdbID


def movie_text(movie):
    """Робить з словника OMDb гарний текст картки."""
    # TODO Завдання 5


# TODO Завдання 5: обробник кнопок "movie_" (картка з постером)


# TODO Завдання 7: обробник кнопок "save_"


# TODO Завдання 8: команда /list і обробник кнопок "del_"


# TODO Завдання 6: пошук звичайним текстом — В КІНЦІ!


print("Бот запущений! Зупинити: Ctrl+C")
bot.infinity_polling()
