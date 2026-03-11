import logging

logger = logging.getLogger(__name__)

import json
from models import Skins, obj
from typing import Dict


def read_info(file_path: str = "Skindata.json") -> dict:
    """
    Читає весь джисон файл зі скінами
    """
    with open(file_path, "r", encoding="utf-8") as file:

        data = json.load(file)
    return data


def read(file_path: str = "Skindata.json", user_id: int | None = None) -> dict | None:
    """
    Читає скіни конкретного користувача по user_id.
    """
    if user_id is None:
        logging.warning("No user id")
        return None

    with open(file_path, "r", encoding="utf-8") as file:
        data = json.load(file)

    return data.get(str(user_id))


def add_skins(
    file_path: str = "Skindata.json",
    user_id: int | None = None,
    skin_data: Skins = None
):
    """
    Додає новий скін користувачу у JSON файл
    """
    if user_id is None or skin_data is None:
        return None

    with open(file_path, "r", encoding="utf-8") as file:
        all_data = json.load(file)

    user_id = str(user_id)

    if user_id not in all_data:
        all_data[user_id] = []

    all_data[user_id].append(skin_data.model_dump())

    with open(file_path, "w", encoding="utf-8") as file:
        json.dump(all_data, file, ensure_ascii=False, indent=4)


# add_skins(user_id=1, skin_data=obj)