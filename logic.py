"""
logic.py — «мозг» EcoSort: поиск, баллы, статистика, достижения, тренажёр.
Здесь НЕТ Tkinter, поэтому эту часть легко проверять отдельно.
Тексты берутся на выбранном языке через i18n.t() и data.text().
"""
import random
from datetime import date, datetime, timedelta

import data
import i18n
from i18n import t


# =====================================================================
# 1. ПОИСК ОТХОДОВ
# =====================================================================
def normalize(text):
    """Приводит текст к нижнему регистру: «Ёж» и «еж» считаются одинаковыми."""
    return text.strip().lower().replace("ё", "е")


def make_stem(word):
    """
    Укорачивает слово, чтобы искать по основе:
    «батарейки» находит «батарейка», «batteries» находит «battery».
    """
    if i18n.get_language() == "en":
        if word.endswith("ies") and len(word) > 4:
            return word[:-3] + "y"
        if word.endswith("es") and len(word) > 4:
            return word[:-2]
        if word.endswith("s") and len(word) > 3:
            return word[:-1]
        return word
    return word[:-1] if len(word) > 3 else word


def get_all_items(custom_items):
    """
    Объединяет встроенную базу и предметы пользователя (на текущем языке).
    Ключ — id предмета; для своих предметов ключ имеет вид "custom:название".
    """
    items = {}
    for item_id in data.BUILTIN_ITEMS:
        items[item_id] = data.localized_item(item_id)
    for name, category in custom_items.items():
        if category in data.CATEGORIES:
            items["custom:" + name] = {
                "category": category,
                "name": name,
                "how": data.category_text(category, "prepare"),
                "mistake": t("custom_mistake"),
            }
    return items


def search_items(query, custom_items):
    """Возвращает список (ключ, название) предметов, подходящих под запрос."""
    words = [make_stem(word) for word in normalize(query).split()]
    found = []
    for key, info in get_all_items(custom_items).items():
        clean_name = normalize(info["name"])
        # предмет подходит, если в нём есть все слова запроса
        if all(word in clean_name for word in words):
            found.append((key, info["name"]))
    return sorted(found, key=lambda pair: normalize(pair[1]))


def get_item_info(key, custom_items):
    """Возвращает информацию о предмете по ключу или None."""
    return get_all_items(custom_items).get(key)


def add_custom_item(user, name, category):
    """Добавляет новый предмет в пользовательскую базу."""
    name = name.strip().lower()
    if name == "":
        raise ValueError(t("err_item_name"))
    if len(name) > 40:
        raise ValueError(t("err_item_long"))
    if category not in data.CATEGORIES:
        raise ValueError(t("err_item_category"))
    existing = [normalize(info["name"]) for info in get_all_items(user["custom_items"]).values()]
    if normalize(name) in existing:
        raise ValueError(t("err_item_exists"))
    user["custom_items"][name] = category


# =====================================================================
# 2. ЖУРНАЛ СОРТИРОВКИ И БАЛЛЫ
# =====================================================================
def validate_grams(text):
    """Проверяет введённое количество граммов и возвращает целое число."""
    text = text.strip()
    if text == "":
        raise ValueError(t("err_grams_empty"))
    try:
        grams = int(text)
    except ValueError:
        raise ValueError(t("err_grams_int"))
    if grams <= 0:
        raise ValueError(t("err_grams_positive"))
    if grams > data.MAX_GRAMS:
        raise ValueError(t("err_grams_max", max=data.MAX_GRAMS))
    return grams


def calculate_points(grams, recycled, first_today):
    """Считает баллы за одну запись."""
    units = max(1, grams // data.POINTS["gram_step"])
    points = units * data.POINTS["sort"]
    if recycled:
        points += units * data.POINTS["recycle_bonus"]
    if first_today:
        points += data.POINTS["first_of_day"]
    return points


def add_record(user, category, grams, recycled):
    """
    Добавляет запись в журнал, начисляет баллы и проверяет достижения.
    category — id категории. Возвращает (запись, список новых достижений).
    """
    now = datetime.now()
    today = now.date().isoformat()
    first_today = not any(r["date"] == today for r in user["records"])
    points = calculate_points(grams, recycled, first_today)
    record = {
        "id": user["next_id"],
        "date": today,
        "time": now.strftime("%H:%M"),
        "category": category,
        "grams": grams,
        "recycled": recycled,
        "points": points,
    }
    user["records"].append(record)
    user["next_id"] += 1
    user["points"] += points
    return record, check_achievements(user)


def delete_record(user, record_id):
    """Удаляет запись и снимает баллы, которые за неё дали."""
    for record in user["records"]:
        if record["id"] == record_id:
            user["records"].remove(record)
            user["points"] = max(0, user["points"] - record["points"])
            return True
    return False


# =====================================================================
# 3. УРОВНИ
# =====================================================================
def get_level(points):
    """Возвращает (название уровня, баллы начала уровня, баллы следующего или None)."""
    level_key, level_min, next_min = data.LEVELS[0][1], 0, None
    for index, (minimum, key) in enumerate(data.LEVELS):
        if points >= minimum:
            level_key = key
            level_min = minimum
            if index + 1 < len(data.LEVELS):
                next_min = data.LEVELS[index + 1][0]
            else:
                next_min = None
    return t(level_key), level_min, next_min


def level_percent(points):
    """Процент пути до следующего уровня (для полосы прогресса)."""
    _, level_min, next_min = get_level(points)
    if next_min is None:
        return 100
    return (points - level_min) * 100 // (next_min - level_min)


# =====================================================================
# 4. СТАТИСТИКА
# =====================================================================
def percent(part, whole):
    """Какой процент составляет part от whole."""
    return round(part * 100 / whole) if whole else 0


def stats_by_category(records):
    """Для каждой категории (id): всего грамм, на переработку, процент."""
    stats = {cat: {"total": 0, "recycled": 0, "percent": 0} for cat in data.CATEGORY_IDS}
    for record in records:
        item = stats[record["category"]]
        item["total"] += record["grams"]
        if record["recycled"]:
            item["recycled"] += record["grams"]
    for item in stats.values():
        item["percent"] = percent(item["recycled"], item["total"])
    return stats


def total_stats(records):
    """Общие показатели по всем отходам (top_category — id категории или None)."""
    by_category = stats_by_category(records)
    total = sum(item["total"] for item in by_category.values())
    recycled = sum(item["recycled"] for item in by_category.values())
    non_recyclable = by_category[data.NON_RECYCLABLE]["total"]
    top_category = None
    if total > 0:
        top_category = max(data.CATEGORY_IDS, key=lambda cat: by_category[cat]["total"])
    return {
        "total": total,
        "recycled": recycled,
        "percent": percent(recycled, total),
        "non_recyclable": non_recyclable,
        "non_recyclable_percent": percent(non_recyclable, total),
        "top_category": top_category,
    }


def last_days(records, days=7):
    """Данные за последние дни: список (дата 'дд.мм', всего грамм, на переработку)."""
    today = date.today()
    result = []
    for offset in range(days - 1, -1, -1):
        day = today - timedelta(days=offset)
        key = day.isoformat()
        total = sum(r["grams"] for r in records if r["date"] == key)
        recycled = sum(r["grams"] for r in records if r["date"] == key and r["recycled"])
        result.append((day.strftime("%d.%m"), total, recycled))
    return result


def calc_effect(records):
    """
    Приблизительный эффект: сколько грамм не попало на свалку и сколько кг CO2 сэкономлено.
    Числа учебные и ориентировочные.
    """
    diverted = 0
    co2 = 0.0
    for record in records:
        if record["recycled"]:
            diverted += record["grams"]
            co2 += record["grams"] / 1000 * data.CO2_SAVED_PER_KG[record["category"]]
    return diverted, round(co2, 2)


# =====================================================================
# 5. НЕДЕЛЬНАЯ ЦЕЛЬ СОКРАЩЕНИЯ
# =====================================================================
def set_goal(user, text):
    """Задаёт недельный лимит неперерабатываемых отходов (в граммах)."""
    try:
        limit = int(text.strip())
    except ValueError:
        raise ValueError(t("err_goal_int"))
    if limit <= 0 or limit > 100000:
        raise ValueError(t("err_goal_range"))
    user["goal"]["limit_grams"] = limit


def goal_progress(user):
    """Сколько неперерабатываемых отходов накопилось за текущую неделю (пн–вс)."""
    today = date.today()
    week_start = (today - timedelta(days=today.weekday())).isoformat()
    week_records = [r for r in user["records"] if r["date"] >= week_start]
    week_total = sum(r["grams"] for r in week_records)
    used = sum(r["grams"] for r in week_records if r["category"] == data.NON_RECYCLABLE)
    limit = user["goal"]["limit_grams"]
    return {
        "limit": limit,
        "used": used,
        "week_total": week_total,
        "percent": percent(used, limit) if limit else 0,
    }


# =====================================================================
# 6. ДОСТИЖЕНИЯ (только за действия с отходами)
# =====================================================================
def grams_in_category(user, category):
    """Сколько грамм этой категории отсортировано."""
    return sum(r["grams"] for r in user["records"] if r["category"] == category)


def longest_streak(records):
    """Самая длинная серия дней подряд, в которые были записи."""
    days = sorted({date.fromisoformat(r["date"]) for r in records})
    best = 0
    current = 0
    previous = None
    for day in days:
        if previous is not None and (day - previous).days == 1:
            current += 1
        else:
            current = 1
        best = max(best, current)
        previous = day
    return best


def has_no_waste_day(records):
    """Был ли день, когда от 100 г отходов и ВСЁ отправлено на переработку."""
    totals = {}
    for record in records:
        day = totals.setdefault(record["date"], {"all": 0, "recycled": 0})
        day["all"] += record["grams"]
        if record["recycled"]:
            day["recycled"] += record["grams"]
    for day in totals.values():
        if day["all"] >= 100 and day["all"] == day["recycled"]:
            return True
    return False


def check_first_step(user):
    return len(user["records"]) >= 1


def check_glass_master(user):
    return grams_in_category(user, data.GLASS) >= 1000


def check_plastic_expert(user):
    return user["quiz"]["by_category"].get(data.PLASTIC, 0) >= 10


def check_no_waste_day(user):
    return has_no_waste_day(user["records"])


def check_week_care(user):
    return longest_streak(user["records"]) >= 7


def check_recycler(user):
    return total_stats(user["records"])["recycled"] >= 5000


def check_quiz_pro(user):
    return user["quiz"]["correct"] >= 10


def check_sharp_eye(user):
    return user["quiz"]["best_streak"] >= 5


def check_reducer(user):
    progress = goal_progress(user)
    return (progress["limit"] > 0 and progress["week_total"] >= 1000
            and progress["used"] <= progress["limit"])


def check_composter(user):
    return grams_in_category(user, data.ORGANIC) >= 2000


def check_all_categories(user):
    return all(grams_in_category(user, cat) > 0 for cat in data.CATEGORY_IDS)


# Словарь: id достижения -> функция проверки
ACHIEVEMENT_CHECKS = {
    "first_step": check_first_step,
    "glass_master": check_glass_master,
    "plastic_expert": check_plastic_expert,
    "no_waste_day": check_no_waste_day,
    "week_care": check_week_care,
    "recycler": check_recycler,
    "quiz_pro": check_quiz_pro,
    "sharp_eye": check_sharp_eye,
    "reducer": check_reducer,
    "composter": check_composter,
    "all_categories": check_all_categories,
}


def check_achievements(user):
    """Проверяет все достижения и возвращает список только что полученных."""
    new_ones = []
    for achievement in data.ACHIEVEMENTS:
        key = achievement["id"]
        if key in user["achievements"]:
            continue
        if ACHIEVEMENT_CHECKS[key](user):
            user["achievements"].append(key)
            new_ones.append(achievement)
    return new_ones


# =====================================================================
# 7. ТРЕНАЖЁР «СОРТИРОВЩИК»
# =====================================================================
def pick_quiz_item(custom_items, last_key=None):
    """Выбирает случайный предмет (ключ), не такой же, как прошлый."""
    keys = list(get_all_items(custom_items))
    if last_key in keys and len(keys) > 1:
        keys.remove(last_key)
    return random.choice(keys)


def answer_quiz(user, item_key, chosen_category):
    """
    Проверяет ответ в тренажёре (chosen_category — id) и обновляет статистику.
    Возвращает (верно ли, начислено баллов, новые достижения).
    """
    items = get_all_items(user["custom_items"])
    right_category = items[item_key]["category"]
    quiz = user["quiz"]
    correct = chosen_category == right_category
    earned = 0
    if correct:
        quiz["correct"] += 1
        quiz["streak"] += 1
        quiz["best_streak"] = max(quiz["best_streak"], quiz["streak"])
        by_category = quiz["by_category"]
        by_category[right_category] = by_category.get(right_category, 0) + 1
        earned = data.POINTS["quiz_correct"]
        user["points"] += earned
    else:
        quiz["wrong"] += 1
        quiz["streak"] = 0
    return correct, earned, check_achievements(user)


# =====================================================================
# 8. СОВЕТЫ
# =====================================================================
def format_tip(theme_id, tip):
    """Собирает строку совета: [Тема] текст."""
    return "[" + t("theme_" + theme_id) + "] " + data.text(tip)


def get_daily_tip():
    """Совет дня: каждый день берётся следующий совет по кругу."""
    index = date.today().toordinal() % len(data.TIPS)
    theme_id, tip = data.TIPS[index]
    return format_tip(theme_id, tip)


def random_tip(theme_id=None):
    """Случайный совет (можно выбрать тему по id; None — любая тема)."""
    tips = [item for item in data.TIPS if theme_id in (None, item[0])]
    chosen_theme, tip = random.choice(tips)
    return format_tip(chosen_theme, tip)