"""
storage.py — работа с файлом user_data.json.
Загрузка и сохранение данных пользователя.
В файле категории хранятся как id ("plastic", "glass"...), поэтому
данные не зависят от выбранного языка.
"""
import json
import os

import data

# Файлы лежат рядом с программой
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_FILE = os.path.join(BASE_DIR, "user_data.json")
BACKUP_FILE = os.path.join(BASE_DIR, "user_data.backup.json")

# Какие поля должна иметь каждая запись в журнале
RECORD_KEYS = ["id", "date", "time", "category", "grams", "recycled", "points"]

# Старая версия программы хранила русские названия категорий.
# Эта таблица превращает их в id: «Стекло» -> "glass".
OLD_RU_NAMES = {data.CATEGORIES[cat]["name"]["ru"]: cat for cat in data.CATEGORY_IDS}
OLD_DEFAULT_NAME = "Эко-друг"


def make_default_user():
    """Создаёт пустые данные нового пользователя."""
    return {
        "name": "",             # пустое имя = стандартное имя на выбранном языке
        "points": 0,
        "next_id": 1,
        "records": [],          # журнал сортировки
        "achievements": [],     # id полученных достижений
        "goal": {"limit_grams": 0},
        "custom_items": {},     # предметы пользователя: название -> id категории
        "quiz": {"correct": 0, "wrong": 0, "streak": 0, "best_streak": 0, "by_category": {}},
    }


def to_category_id(value):
    """Превращает старое русское название категории в id (id остаётся как есть)."""
    return OLD_RU_NAMES.get(value, value)


def migrate_old_format(user):
    """Переводит данные старой версии (русские названия категорий) в id."""
    for record in user["records"]:
        if isinstance(record, dict) and "category" in record:
            record["category"] = to_category_id(record["category"])
    user["custom_items"] = {name: to_category_id(cat)
                            for name, cat in user["custom_items"].items()}
    user["quiz"]["by_category"] = {to_category_id(cat): count
                                   for cat, count in user["quiz"]["by_category"].items()}
    if user["name"] == OLD_DEFAULT_NAME:
        user["name"] = ""


def clean_records(records):
    """Оставляет только правильные записи (на случай ручной правки файла)."""
    good = []
    for record in records:
        if not isinstance(record, dict):
            continue
        if not all(key in record for key in RECORD_KEYS):
            continue
        if record["category"] not in data.CATEGORIES:
            continue
        good.append(record)
    return good


def merge_with_defaults(loaded):
    """Накладывает загруженные данные на шаблон, чтобы все поля существовали."""
    user = make_default_user()
    for key, default in user.items():
        value = loaded.get(key, default)
        if type(value) != type(default):   # неверный тип — берём значение по умолчанию
            value = default
        user[key] = value
    # Вложенные словари дополняем недостающими ключами
    for key, default in make_default_user()["quiz"].items():
        user["quiz"].setdefault(key, default)
    user["goal"].setdefault("limit_grams", 0)
    migrate_old_format(user)
    user["records"] = clean_records(user["records"])
    user["custom_items"] = {name: cat for name, cat in user["custom_items"].items()
                            if cat in data.CATEGORIES}
    return user


def load_user_data():
    """
    Загружает данные из JSON.
    Возвращает (данные, статус). Статус:
      ""          — всё хорошо,
      "backup"    — файл был повреждён, копия сохранена,
      "nobackup"  — файл был повреждён, копию сделать не удалось.
    """
    if not os.path.exists(DATA_FILE):
        return make_default_user(), ""
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as file:
            loaded = json.load(file)
        if not isinstance(loaded, dict):
            raise ValueError("В файле хранится не словарь данных.")
        return merge_with_defaults(loaded), ""
    except (ValueError, OSError):
        # Файл повреждён: сохраняем копию и начинаем с чистого листа
        try:
            os.replace(DATA_FILE, BACKUP_FILE)
            status = "backup"
        except OSError:
            status = "nobackup"
        return make_default_user(), status


def save_user_data(user):
    """
    Сохраняет данные в JSON.
    Возвращает пустую строку при успехе или текст ошибки.
    """
    temp_file = DATA_FILE + ".tmp"
    try:
        with open(temp_file, "w", encoding="utf-8") as file:
            json.dump(user, file, ensure_ascii=False, indent=2)
        os.replace(temp_file, DATA_FILE)   # заменяем старый файл новым целиком
    except (OSError, TypeError) as error:
        return str(error)
    return ""