import logging

logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(levelname)s - %(message)s',
        handlers=[
            logging.FileHandler("bot_logger.log", mode="a", encoding="utf-8"),
            logging.StreamHandler()
        ]
    )

import logging
import asyncio
import sys
import json
from aiogram import Bot, Dispatcher, html, F
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from aiogram.filters import Command, CommandStart, StateFilter
from aiogram.types import Message, CallbackQuery
from aiogram.fsm.context import FSMContext
from keyboards import create_genre_keyboard
from state_machine import SkinForm, Skinfind
from data import add_skins
from models import Skins
from commands import START_COMMAND, list_hint_commands
import functools

TOKEN = "8396145782:AAHjAC2oWrrrNTDmWz6UYvfcWw6q3k6YYgY"

def async_log_function_call(func):
    @functools.wraps(func)
    async def wrapper(*args, **kwargs):
        logger = logging.getLogger(__name__)
        logger.info(f"Відбувся виклик функції '{func.__name__}'")
        return await func(*args, **kwargs)
    return wrapper


dp = Dispatcher()
user_data = {}

# --- START ---
@dp.message(CommandStart())
async def start_handler(message: Message):
    """
    це функція старт
    """
    await message.answer(
        f"Hello, {html.bold(message.from_user.full_name)}!"
    )

# --- HELP ---
@dp.message(Command("help"))
@async_log_function_call
async def help_handler(message: Message):
    """
    ця функція обробляє хелп
    """
    text = (
        "Ось що я вмію:\n\n"
        "/start - Перезапустити бота\n"
        "/help - Довідка\n"
        "/shop - Магазин скінів\n"
        "/add_skin - Додати скін"
    )
    logging.info("Запустився хелп")
    await message.answer(text)

# --- SHOP ---
@dp.message(Command("shop"))
@async_log_function_call
async def shop_command(message: Message):
    """
    ця функція обробляє шоп
    """
    logging.info("Запущено магазин")
    await message.answer(
        "Обери скін:",
        reply_markup=create_genre_keyboard()
    )

# ---------- add_skin ----------
@dp.message(Command("add_skins"))
@async_log_function_call
async def add_skin_command(message: Message):
    """
    ця функція обробляє додавання скінів
    """
    logging.info("Запущено додавання")
    await message.answer("Напиши 'додати' щоб додати скін")

@dp.message(SkinForm.name)
@async_log_function_call
async def add_skin_name(message: Message, state: FSMContext):
    await state.update_data(name=message.text)
    await message.answer("Введи ціну:")
    await state.set_state(SkinForm.price)

@dp.message(SkinForm.price)
@async_log_function_call
async def add_skin_price(message: Message, state: FSMContext):

    await state.update_data(price=message.text)

    logging.info(f"Ціна введена: {message.text}")

    await message.answer("Введи тип зброї:")
    await state.set_state(SkinForm.type_skin)


@dp.message(SkinForm.type_skin)
@async_log_function_call
async def add_skin_type(message: Message, state: FSMContext):

    await state.update_data(type_skin=message.text)

    data = await state.get_data()
    task_data = Skins(**data)

    add_skins(
        user_id=message.from_user.id,
        skin_data=task_data
    )

    logging.info("Скін збережено")

    await message.answer("✅ Скін збережено!")
    await state.clear()

@dp.message()
@async_log_function_call
async def add_skin_start(message: Message, state: FSMContext):
    """
    ця функція обробляє додавання
    """
    if message.text and message.text.lower() == "додати":
        logging.info("Збережено ім'я")
        await message.answer("Введи назву скіна:")
        await state.set_state(SkinForm.name)

# ---------- callback клавіатури ----------
@dp.callback_query(F.data.startswith("weapon_"))
@async_log_function_call
async def weapon_callback(callback: CallbackQuery):

    skin_name = callback.data.replace("weapon_", "")

    with open("Skindata.json", "r", encoding="utf-8") as file:
        data = json.load(file)

    for user_id in data:
        for skin in data[user_id]:

            if skin["name"] == skin_name:

                name = skin["name"]
                price = skin["price"]
                weapon = skin.get("type_skin", "Unknown")

                logging.info("Ціна вивелась")

                await callback.message.answer(
                    f"🎮 {name}\n"
                    f"🔫 Зброя: {weapon}\n\n"
                    f"💰 Ціна: {price} грн\n\n"
                    f"💳 Карта: 4444 1111 2222 3333\n\n"
                    f"📸 Не забудь прикріпити Steam Trade в описі переказу\n"
                    f"та скинути скрін адміну 👇\n\n"
                    f"👉 @asdanabvav"
                )

                await callback.answer()
                return

# ---------- search ----------
@dp.message(Command("search"))
@async_log_function_call
async def start_search(message: Message, state: FSMContext):
    """
    ця функція пошук
    """
    await message.answer("Enter the subject name you want to find:")
    await state.set_state(Skinfind.find_skin)

@dp.message(Skinfind.find_skin)
@async_log_function_call
async def show_search_results(message: Message, state: FSMContext):
    query = message.text.lower()

    user_data = Skinfind(user_id=str(message.from_user.id))

    await message.answer(str(user_data))
    await state.clear()


async def main():
    """
    ця функція обробляє токен
    """
    bot = Bot(
        token=TOKEN,
        default=DefaultBotProperties(parse_mode=ParseMode.HTML)
    )

    await bot.set_my_commands([com for com in list_hint_commands])
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())