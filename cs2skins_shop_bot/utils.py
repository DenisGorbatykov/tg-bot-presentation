import logging

logger = logging.getLogger(__name__)
import json

def get_skins(file_path: str = "data.json", skin_id: int | None = None) -> list[dict] | dict:
    with open(file_path, 'r', encoding="utf-8") as fp:
        skins = json.load(fp)
        if skin_id is not None and skin_id < len(skins):
            return skins[skin_id]
        return skins


if __name__ == "__main__":
    print(get_skins())