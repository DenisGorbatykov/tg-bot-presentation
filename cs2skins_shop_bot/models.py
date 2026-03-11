import logging

logger = logging.getLogger(__name__)

from pydantic import BaseModel
from typing import Literal


class Skins(BaseModel):
    name: str
    price: int
    type_skin: str


skins1 = {
    "name": 'Slate',
    "price": 100,
    "type_skin": "Ak-47"
}

obj = Skins(**skins1)