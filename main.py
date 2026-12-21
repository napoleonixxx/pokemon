import telebot
from config import token
from logic import Pokemon

bot = telebot.TeleBot(token)


@bot.message_handler(commands=['go'])
def go(message):
    username = message.from_user.username
    if username not in Pokemon.pokemons:
        pokemon = Pokemon(username)
        bot.send_message(message.chat.id, pokemon.info())
        bot.send_photo(message.chat.id, pokemon.show_img())
    else:
        bot.reply_to(message, "Ты уже создал себе покемона!")


@bot.message_handler(commands=['info'])
def info(message):
    username = message.from_user.username
    if username in Pokemon.pokemons:
        pokemon = Pokemon.pokemons[username]
        bot.send_message(message.chat.id, pokemon.info())
        bot.send_photo(message.chat.id, pokemon.show_img())
    else:
        bot.reply_to(message, "У тебя ещё нет покемона. Напиши /go, чтобы создать его.")


@bot.message_handler(commands=['rename'])
def rename(message):
    username = message.from_user.username
    if username not in Pokemon.pokemons:
        bot.reply_to(message, "Сначала создай покемона командой /go")
        return


    parts = message.text.split(maxsplit=1)
    if len(parts) < 2:
        bot.reply_to(message, "Напиши новое имя через пробел. Пример: /rename Пика")
        return

    pokemon = Pokemon.pokemons[username]
    try:
        pokemon.set_name(parts[1])
        bot.reply_to(message, f"Имя изменено! Теперь твоего покемона зовут {pokemon.get_name()}.")
    except ValueError as e:
        bot.reply_to(message, str(e))

@bot.message_handler(commands=['train'])
def train(message):
    username = message.from_user.username
    if username in Pokemon.pokemons:
        pokemon = Pokemon.pokemons[username]
        result = pokemon.train()
        bot.reply_to(message, result)
    else:
        bot.reply_to(message, "Сначала создай покемона командой /go")

bot.infinity_polling(none_stop=True)
