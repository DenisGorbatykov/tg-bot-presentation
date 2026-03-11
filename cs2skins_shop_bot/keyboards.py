import json
from aiogram.utils.keyboard import InlineKeyboardBuilder


def create_genre_keyboard():

    builder = InlineKeyboardBuilder()

    with open("Skindata.json", "r", encoding="utf-8") as file:
        data = json.load(file)

    # проходимо по всіх користувачах
    for user_id in data:

        skins = data[user_id]

        for skin in skins:

            builder.button(
                text=f"{skin['name']} | {skin['price']}₴",
                callback_data=f"weapon_{skin['name']}"
            )

    builder.adjust(2)

    return builder.as_markup()