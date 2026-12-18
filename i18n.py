"""
i18n.py — переводы интерфейса EcoSort (русский и English).
Здесь хранятся ВСЕ тексты окон и сообщений, а также выбранный язык.
Использование в других файлах:  t("ключ")  или  t("ключ", name="Аня").
Этот файл ничего не импортирует из других файлов программы (так нет «круговых» импортов).
"""

# Доступные языки: код -> название на кнопке стартового экрана
LANGUAGES = {
    "ru": "Русский",
    "en": "English",
}

DEFAULT_LANGUAGE = "ru"

# Выбранный язык (меняется функцией set_language)
_current_language = DEFAULT_LANGUAGE


def set_language(code):
    """Запоминает выбранный язык. Неизвестный код игнорируется."""
    global _current_language
    if code in LANGUAGES:
        _current_language = code


def get_language():
    """Возвращает код текущего языка: "ru" или "en"."""
    return _current_language


# ---------------------------------------------------------------------
# Тексты. Формат: "ключ": {"ru": "...", "en": "..."}
# Места для подстановки значений записаны в фигурных скобках: {points}
# ---------------------------------------------------------------------
TEXTS = {
    # ----- Общее -----
    "app_title": {"ru": "EcoSort — помощник по сортировке отходов",
                  "en": "EcoSort — waste sorting helper"},
    "default_name": {"ru": "Эко-друг", "en": "Eco-friend"},
    "yes": {"ru": "да", "en": "yes"},
    "no": {"ru": "нет", "en": "no"},
    "done_title": {"ru": "Готово", "en": "Done"},
    "hint_title": {"ru": "Подсказка", "en": "Hint"},
    "check_input_title": {"ru": "Проверь ввод", "en": "Check your input"},

    # ----- Загрузка и сохранение -----
    "load_title": {"ru": "Загрузка данных", "en": "Loading data"},
    "corrupt_backup": {
        "ru": "Файл user_data.json был повреждён.\nЕго копия сохранена как user_data.backup.json, "
              "а программа начала с чистого листа.",
        "en": "The file user_data.json was damaged.\nA copy was saved as user_data.backup.json "
              "and the program started with empty data."},
    "corrupt_nobackup": {
        "ru": "Файл user_data.json был повреждён, и сделать его копию не удалось.\n"
              "Программа начала с чистого листа.",
        "en": "The file user_data.json was damaged and a copy could not be made.\n"
              "The program started with empty data."},
    "save_error_title": {"ru": "Ошибка сохранения", "en": "Save error"},
    "save_error_text": {"ru": "Не удалось сохранить данные:\n{error}",
                        "en": "Could not save the data:\n{error}"},

    # ----- Верхняя панель -----
    "header_player": {"ru": "Игрок: {name}", "en": "Player: {name}"},
    "header_points": {"ru": "Баллы: {points} · Уровень: {level}",
                      "en": "Points: {points} · Level: {level}"},
    "header_next": {"ru": " · до следующего уровня: {left}",
                    "en": " · to next level: {left}"},
    "btn_change_name": {"ru": "Сменить имя", "en": "Change name"},
    "dlg_name_title": {"ru": "Имя игрока", "en": "Player name"},
    "dlg_name_prompt": {"ru": "Как тебя зовут?", "en": "What is your name?"},

    # ----- Уровни -----
    "level_novice": {"ru": "Новичок", "en": "Novice"},
    "level_helper": {"ru": "Помощник природы", "en": "Nature helper"},
    "level_hero": {"ru": "Эко-герой", "en": "Eco hero"},
    "level_guardian": {"ru": "Хранитель планеты", "en": "Guardian of the planet"},

    # ----- Вкладки -----
    "tab_search": {"ru": "Куда выбросить?", "en": "Where to throw?"},
    "tab_categories": {"ru": "Справочник", "en": "Guide"},
    "tab_journal": {"ru": "Журнал", "en": "Journal"},
    "tab_quiz": {"ru": "Сортировщик", "en": "Sorter"},
    "tab_stats": {"ru": "Статистика", "en": "Statistics"},
    "tab_goal": {"ru": "Цель", "en": "Goal"},
    "tab_achievements": {"ru": "Достижения", "en": "Achievements"},
    "tab_tips": {"ru": "Экосоветы", "en": "Eco tips"},

    # ----- Вкладка «Куда выбросить?» -----
    "tip_of_day": {"ru": "Совет дня", "en": "Tip of the day"},
    "search_label": {"ru": "Что выбрасываем?", "en": "What are you throwing away?"},
    "card_pick_title": {"ru": "Выбери предмет", "en": "Pick an item"},
    "card_pick_text": {"ru": "Начни вводить название предмета слева сверху, "
                             "а затем выбери его в списке.",
                       "en": "Start typing the name of an item above, "
                             "then choose it in the list."},
    "not_found_title": {"ru": "Предмет не найден", "en": "Item not found"},
    "not_found_text": {
        "ru": "Такого предмета нет в базе.\nТы можешь добавить его сам: введи название "
              "в строке поиска, выбери категорию внизу и нажми «Добавить предмет».",
        "en": "This item is not in the database.\nYou can add it yourself: type its name "
              "in the search box, choose a category below and press “Add item”."},
    "card_category": {"ru": "Категория: {name}", "en": "Category: {name}"},
    "card_how": {"ru": "Как подготовить:", "en": "How to prepare:"},
    "card_where": {"ru": "Куда нести:", "en": "Where to take it:"},
    "card_mistake": {"ru": "Частая ошибка:", "en": "Common mistake:"},
    "add_box": {"ru": "Нет в базе? Добавь свой предмет (название из строки поиска)",
                "en": "Not in the database? Add your own item (name from the search box)"},
    "btn_add_item": {"ru": "Добавить предмет", "en": "Add item"},
    "add_fail_title": {"ru": "Предмет не добавлен", "en": "Item not added"},
    "item_added": {"ru": "Предмет добавлен в твою базу!", "en": "The item was added to your database!"},
    "custom_mistake": {"ru": "Это предмет, который добавил ты. Проверь местные правила сортировки.",
                       "en": "You added this item yourself. Check your local sorting rules."},
    "err_item_name": {"ru": "Введи название предмета в строке поиска.",
                      "en": "Type the item name in the search box."},
    "err_item_long": {"ru": "Название слишком длинное (максимум 40 символов).",
                      "en": "The name is too long (40 characters at most)."},
    "err_item_category": {"ru": "Сначала выбери категорию для предмета.",
                          "en": "Choose a category for the item first."},
    "err_item_exists": {"ru": "Такой предмет уже есть в базе.",
                        "en": "This item is already in the database."},

    # ----- Справочник -----
    "mistakes_title": {"ru": "Частые ошибки", "en": "Common mistakes"},
    "mistakes_heading": {"ru": "Частые ошибки при сортировке",
                         "en": "Common sorting mistakes"},
    "sec_can": {"ru": "Что можно сдавать:", "en": "What you can put in:"},
    "sec_cannot": {"ru": "Что нельзя:", "en": "What you cannot put in:"},
    "sec_prepare": {"ru": "Как подготовить:", "en": "How to prepare:"},
    "sec_where": {"ru": "Куда нести:", "en": "Where to take it:"},
    "sec_examples": {"ru": "Примеры из базы:", "en": "Examples from the database:"},

    # ----- Журнал -----
    "box_new": {"ru": "Новая запись", "en": "New entry"},
    "lbl_type": {"ru": "Тип отходов:", "en": "Waste type:"},
    "lbl_grams": {"ru": "Граммы:", "en": "Grams:"},
    "chk_recycled": {"ru": "Отправлено на переработку", "en": "Sent for recycling"},
    "btn_add_record": {"ru": "Записать", "en": "Add entry"},
    "weight_hint": {
        "ru": "Примерный вес: пластиковая бутылка ≈ 25 г, жестяная банка ≈ 15 г, "
              "стеклянная бутылка ≈ 300 г.",
        "en": "Approximate weight: plastic bottle ≈ 25 g, tin can ≈ 15 g, "
              "glass bottle ≈ 300 g."},
    "col_date": {"ru": "Дата", "en": "Date"},
    "col_time": {"ru": "Время", "en": "Time"},
    "col_category": {"ru": "Категория", "en": "Category"},
    "col_grams": {"ru": "Граммы", "en": "Grams"},
    "col_recycled": {"ru": "Переработка", "en": "Recycled"},
    "col_points": {"ru": "Баллы", "en": "Points"},
    "btn_delete": {"ru": "Удалить выбранную запись", "en": "Delete selected entry"},
    "err_choose_type": {"ru": "Выбери тип отходов.", "en": "Choose a waste type."},
    "non_recyclable_hint": {
        "ru": "Неперерабатываемые отходы нельзя отправить на переработку. "
              "Запись сохранится без отметки о переработке.",
        "en": "Non-recyclable waste cannot be sent for recycling. "
              "The entry will be saved without the recycling mark."},
    "recorded": {"ru": "Записано! Получено баллов: {points}",
                 "en": "Saved! Points earned: {points}"},
    "delete_title": {"ru": "Удаление записи", "en": "Delete entry"},
    "delete_select": {"ru": "Сначала выбери запись в таблице.",
                      "en": "Select an entry in the table first."},
    "delete_confirm": {"ru": "Удалить запись? Баллы за неё тоже будут сняты.",
                       "en": "Delete this entry? Its points will be removed too."},
    "err_grams_empty": {"ru": "Введи количество граммов.", "en": "Enter the number of grams."},
    "err_grams_int": {"ru": "Граммы нужно ввести целым числом, например 250.",
                      "en": "Grams must be a whole number, for example 250."},
    "err_grams_positive": {"ru": "Количество должно быть больше нуля.",
                           "en": "The amount must be greater than zero."},
    "err_grams_max": {"ru": "Слишком много: в одной записи не больше {max} г.",
                      "en": "Too much: one entry can hold at most {max} g."},

    # ----- Тренажёр -----
    "quiz_question": {"ru": "В какой контейнер это выбросить?",
                      "en": "Which bin does this go in?"},
    "btn_next": {"ru": "Следующий предмет", "en": "Next item"},
    "quiz_correct": {"ru": "Верно! +{points} баллов\n{how}",
                     "en": "Correct! +{points} points\n{how}"},
    "quiz_wrong": {"ru": "Неверно. Правильная категория: {category}.\n{how}\n{mistake}",
                   "en": "Wrong. The right category is: {category}.\n{how}\n{mistake}"},
    "quiz_stats": {
        "ru": "Верно: {correct} · Ошибок: {wrong} · Серия: {streak} · Лучшая серия: {best}",
        "en": "Correct: {correct} · Wrong: {wrong} · Streak: {streak} · Best streak: {best}"},

    # ----- Статистика -----
    "stats_box": {"ru": "По категориям", "en": "By category"},
    "stat_row": {"ru": "{total} г, на переработку {recycled} г ({percent}%)",
                 "en": "{total} g, recycled {recycled} g ({percent}%)"},
    "stat_row_nr": {"ru": "{total} г (не перерабатывается)",
                    "en": "{total} g (not recyclable)"},
    "summary_empty": {
        "ru": "Пока нет записей. Добавь первую запись в журнале, и здесь появится статистика.",
        "en": "No entries yet. Add your first entry in the journal and statistics will appear here."},
    "summary": {
        "ru": "Всего отсортировано: {total} г. На переработку отправлено: {recycled} г "
              "({percent}%).\n"
              "Неперерабатываемых отходов: {nonrec} г ({nonrec_percent}%). "
              "Больше всего: {top}.\n"
              "Эффект (ориентировочная учебная оценка): не попало на свалку {diverted} г, "
              "сэкономлено примерно {co2} кг CO2.",
        "en": "Total sorted: {total} g. Sent for recycling: {recycled} g ({percent}%).\n"
              "Non-recyclable waste: {nonrec} g ({nonrec_percent}%). "
              "Most of all: {top}.\n"
              "Effect (rough educational estimate): kept out of landfill {diverted} g, "
              "about {co2} kg of CO2 saved."},
    "chart_title": {"ru": "Последние 7 дней (серое — всего, зелёное — на переработку), граммы",
                    "en": "Last 7 days (grey — total, green — recycled), grams"},

    # ----- Цель -----
    "goal_intro": {
        "ru": "Поставь недельный лимит неперерабатываемых отходов (в граммах). "
              "Чем меньше таких отходов, тем лучше: сокращай их, выбирай товары "
              "с перерабатываемой упаковкой. Неделя считается с понедельника.",
        "en": "Set a weekly limit for non-recyclable waste (in grams). "
              "The less of it, the better: reduce it and choose goods with recyclable "
              "packaging. The week starts on Monday."},
    "goal_limit_label": {"ru": "Лимит на неделю, г:", "en": "Weekly limit, g:"},
    "btn_set_goal": {"ru": "Поставить цель", "en": "Set goal"},
    "btn_reduce": {"ru": "Как сократить отходы?", "en": "How to reduce waste?"},
    "goal_none": {"ru": "Цель ещё не поставлена.", "en": "No goal has been set yet."},
    "goal_ok": {
        "ru": "Неперерабатываемых за неделю: {used} г из {limit} г ({percent}%). "
              "Осталось: {left} г.",
        "en": "Non-recyclable this week: {used} g of {limit} g ({percent}%). "
              "Left: {left} g."},
    "goal_over": {"ru": "Лимит превышен на {over} г. На следующей неделе получится лучше!",
                  "en": "The limit is exceeded by {over} g. You will do better next week!"},
    "err_goal_int": {"ru": "Лимит нужно ввести целым числом, например 500.",
                     "en": "The limit must be a whole number, for example 500."},
    "err_goal_range": {"ru": "Лимит должен быть от 1 до 100000 г.",
                       "en": "The limit must be from 1 to 100000 g."},

    # ----- Достижения -----
    "ach_popup_title": {"ru": "Новое достижение!", "en": "New achievement!"},

    # ----- Советы -----
    "tips_theme_label": {"ru": "Тема:", "en": "Theme:"},
    "tips_all": {"ru": "Все темы", "en": "All themes"},
    "btn_random_tip": {"ru": "Случайный совет", "en": "Random tip"},
    "theme_reduce": {"ru": "Сократи", "en": "Reduce"},
    "theme_reuse": {"ru": "Используй повторно", "en": "Reuse"},
    "theme_sort": {"ru": "Сортируй", "en": "Sort"},
    "theme_recycle": {"ru": "Сдай", "en": "Recycle"},
}


def t(key, **values):
    """
    Возвращает текст по ключу на выбранном языке.
    Значения для {скобок} передаются именованными аргументами: t("recorded", points=5).
    Если ключа нет, возвращает сам ключ (программа не вылетает).
    """
    entry = TEXTS.get(key)
    if entry is None:
        return key
    text = entry.get(_current_language) or entry[DEFAULT_LANGUAGE]
    if values:
        try:
            text = text.format(**values)
        except (KeyError, IndexError, ValueError):
            pass  # если не хватило значения, показываем текст как есть
    return text