import os
from os.path import split

import telebot
from telebot import types
from dotenv import load_dotenv
from telebot.apihelper import send_message

import omdb       # наш файл omdb.py
import storage    # наш файл storage.py

load_dotenv()
bot = telebot.TeleBot(os.getenv("BOT_TOKEN"))


@bot.message_handler(commands=["start"])
def start(message):
    bot.send_message(
        message.chat.id,
        "🎬 Я кіно-бот!\n/search — знайти фільм\n/list — мій список «Хочу подивитись»"
    )

# @bot.message_handler(commands=["search"])
# def search(message):
#     msg = bot.send_message(message.chat.id,"Введіть назву філма")
#     bot.register_next_step_handler(msg,search_answer)


@bot.message_handler(content_types=["text"])
def search_answer(message):
    show_results(message.chat.id,message.text)





def show_results(chat_id, title):
    """Шукає фільми і надсилає inline-кнопки з результатами."""
    # TODO Завдання 4: send_chat_action, omdb.search_movies, кнопки "movie_" + imdbID
    markup = types.InlineKeyboardMarkup()
    found_films= omdb.search_movies(title)
    if found_films is not None:
        for i in found_films:
            text =  f"Title:{i["Title"]}, year: {i["Year"]}"
            button = types.InlineKeyboardButton(text
                                                ,callback_data="movie_"+i["imdbID"])
            markup.add(button)

        bot.send_message(chat_id, "Movies:",reply_markup=markup)


        print(found_films)


    else:
        bot.send_message(chat_id,"film is not found"
                                 )

def any_call(call):
    return call.data
def is_movie_button(call):
    return call.data.startswith("movie_")


@bot.callback_query_handler(func=is_movie_button)
def show_movie(call):

    movie_id = call.data.replace("movie_", " ")
    info = omdb.get_movie(movie_id)

    bot.send_chat_action(call.message.chat.id,"typing")
    markup = types.InlineKeyboardMarkup()
    movie = movie_text(info)
    print(movie)
    button = types.InlineKeyboardButton("seen",callback_data="save_"+ info["imdbID"])
    markup.add(button)

    if info["Poster"] != "N/A":
        bot.send_photo(call.message.chat.id,info["Poster"],caption=movie,reply_markup=markup)
        return



    bot.send_message(call.message.chat.id,movie,reply_markup=markup)

def is_save_button(call):
    return call.data.startswith("save_")
@bot.callback_query_handler(func=is_save_button)
def save_movie(call):
    movie_id = call.data.replace("save_", "")
    print("користувач відмітив фільм як 'дивився'",movie_id )
    try :
        data = omdb.get_movie(movie_id)
        print("save_button_movie, data:", data)
        storage.add_movie(call.message.chat.id, movie_id, data["Title"])

    except:
        print("Не вдалося підключитися до OMDB")



def movie_text(movie):
    """Робить з словника OMDb гарний текст картки."""
    text = (f"Name:{movie["Title"]}({movie["Year"]})\n"
            f"Imdb:{movie["imdbRating"]}")
    return text



# @bot.message_handler(content_types=["text"])
# def answer_on_text(message):
#     bot.send_message(message.chat.id,"There is no Film with that name")


# TODO Завдання 5: обробник кнопок "movie_" (картка з постером)


# TODO Завдання 7: обробник кнопок "save_"


# TODO Завдання 8: команда /list і обробник кнопок "del_"


# TODO Завдання 6: пошук звичайним текстом — В КІНЦІ!


print("Бот запущений! Зупинити: Ctrl+C")
bot.infinity_polling()
