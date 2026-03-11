import logging

logger = logging.getLogger(__name__)

from aiogram.fsm.state import State, StatesGroup


class SkinForm(StatesGroup):
    name = State()
    price = State()
    type_skin = State()



class Skinfind(StatesGroup):
    find_skin = State()