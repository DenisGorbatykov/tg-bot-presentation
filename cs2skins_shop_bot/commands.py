# commands.py - модуль в якому оголошені всі необхідні команди(та їх фільтри)
import logging

logger = logging.getLogger(__name__)

from aiogram.filters import Command
from aiogram.types import BotCommand


SHOP_COMMAND = Command('shop')
ADD_SKINS_COMMAND = Command('add_skins')
START_COMMAND = Command('start')


SHOP_BOT_COMMAND = BotCommand(command='shop', description="Магазин")
ADD_SKINS_BOT_COMMAND = BotCommand(command='add_skins', description="Продати скін")
START_BOT_COMMAND = BotCommand(command='start', description="Почати розмову")
list_hint_commands = [SHOP_BOT_COMMAND, ADD_SKINS_BOT_COMMAND, START_BOT_COMMAND]