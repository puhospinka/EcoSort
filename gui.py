"""
gui.py — окна и вкладки Tkinter.
Весь расчёт делает logic.py, а этот файл только показывает данные и принимает ввод.
Все тексты берутся через t("ключ") из i18n.py, поэтому программа работает на 2 языках.
"""
import tkinter as tk
from tkinter import ttk, messagebox, simpledialog

import data
import i18n
import logic
import storage
import theme
from i18n import t

GREEN = "#164B35"
FONT = ("Segoe UI", 11)
FONT_BOLD = ("Segoe UI", 11, "bold")
FONT_BIG = ("Segoe UI", 14, "bold")


# =====================================================================
# Стартовый экран: выбор языка
# =====================================================================
class LanguageScreen:
    """Окно выбора языка. После выбора запускает основную программу."""

    def __init__(self, root, on_choose):
        self.root = root
        self.on_choose = on_choose
        self.frame = tk.Frame(root, padx=40, pady=30)
        self.frame.pack(expand=True)
        tk.Label(self.frame, text="♻ EcoSort", font=("Segoe UI", 22, "bold"), fg=GREEN).pack()
        tk.Label(self.frame, text="Выберите язык\nChoose a language",
                 font=FONT_BIG).pack(pady=15)
        # Для каждого языка из i18n.LANGUAGES создаём свою кнопку
        for code, name in i18n.LANGUAGES.items():
            tk.Button(self.frame, text=name, width=18, height=2, font=FONT_BIG, bg="#2E8B57", fg="white", relief="flat",
                      command=lambda c=code: self.choose(c)).pack(pady=6)

    def choose(self, code):
        """Запоминает язык, убирает стартовый экран и запускает программу."""
        i18n.set_language(code)
        self.frame.destroy()
        self.on_choose()


# =====================================================================
# Главное окно
# =====================================================================
class EcoSortApp:
    """Главное окно программы (создаётся ПОСЛЕ выбора языка)."""

    def __init__(self, root, on_logout):
        self.root = root
        root.title(t("app_title"))
        root.minsize(940, 640)

        # Загружаем данные пользователя из JSON
        self.user, status = storage.load_user_data()
        self.current_quiz_item = None

        self.build_header()
        self.notebook = ttk.Notebook(root, style="Side.TNotebook")
        self.notebook.pack(fill="both", expand=True, padx=8, pady=8)

        self.build_search_tab()
        self.build_categories_tab()
        self.build_journal_tab()
        self.build_quiz_tab()
        self.build_stats_tab()
        self.build_goal_tab()
        self.build_achievements_tab()
        self.build_tips_tab()

        theme.sidebar(self, on_logout)
        self.refresh_all()
        self.update_search()
        self.next_quiz_question()
        if status:
            messagebox.showwarning(t("load_title"), t("corrupt_" + status))

    # ------------------------------------------------------------------
    # Общие вспомогательные функции
    # ------------------------------------------------------------------
    def add_tab(self, title):
        """Создаёт новую вкладку и возвращает её."""
        frame = ttk.Frame(self.notebook, padding=10)
        self.notebook.add(frame, text=title)
        return frame

    def save(self):
        """Сохраняет данные в JSON; при ошибке показывает сообщение."""
        error = storage.save_user_data(self.user)
        if error:
            messagebox.showerror(t("save_error_title"), t("save_error_text", error=error))

    def show_achievements(self, new_achievements):
        """Показывает всплывающее окно для каждого нового достижения."""
        for achievement in new_achievements:
            messagebox.showinfo(t("ach_popup_title"),
                                data.text(achievement["title"]) + "\n\n"
                                + data.text(achievement["description"]))

    def category_from_name(self, name):
        """По названию категории (на текущем языке) находит её id или None."""
        for category in data.CATEGORY_IDS:
            if data.category_name(category) == name:
                return category
        return None

    def category_names(self):
        """Список названий всех категорий на текущем языке."""
        return [data.category_name(category) for category in data.CATEGORY_IDS]

    def player_name(self):
        """Имя игрока (если не задано — стандартное имя на выбранном языке)."""
        return self.user["name"] or t("default_name")

    def refresh_all(self):
        """Обновляет все вкладки после любого изменения данных."""
        self.update_header()
        self.refresh_journal()
        self.refresh_stats()
        self.refresh_goal()
        self.refresh_achievements()
        self.refresh_quiz_stats()

    # ------------------------------------------------------------------
    # Верхняя панель: имя, баллы, уровень
    # ------------------------------------------------------------------
    def build_header(self):
        header = tk.Frame(self.root, bg=GREEN, padx=12, pady=8)
        header.pack(fill="x")
        header.columnconfigure(0, weight=1)
        tk.Label(header, text="♻ " + t("app_title"), font=("Segoe UI", 16, "bold"),
                 bg=GREEN, fg="white").grid(row=0, column=0, sticky="w")
        self.user_label = tk.Label(header, font=FONT, bg=GREEN, fg="white")
        self.user_label.grid(row=1, column=0, sticky="w")
        self.points_label = tk.Label(header, font=FONT_BOLD, bg=GREEN, fg="white")
        self.points_label.grid(row=0, column=1, sticky="e")
        self.level_bar = ttk.Progressbar(header, length=220, maximum=100)
        self.level_bar.grid(row=1, column=1, sticky="e")
        ttk.Button(header, text=t("btn_change_name"), command=self.change_name).grid(
            row=0, column=2, rowspan=2, padx=(12, 0))

    def update_header(self):
        points = self.user["points"]
        level_name, _, next_min = logic.get_level(points)
        self.user_label.config(text=t("header_player", name=self.player_name()))
        text = t("header_points", points=points, level=level_name)
        if next_min is not None:
            text += t("header_next", left=next_min - points)
        self.points_label.config(text=text)
        self.level_bar["value"] = logic.level_percent(points)

    def change_name(self):
        name = simpledialog.askstring(t("dlg_name_title"), t("dlg_name_prompt"),
                                      initialvalue=self.player_name(), parent=self.root)
        if name and name.strip():
            self.user["name"] = name.strip()[:30]
            self.save()
            self.update_header()

    # ------------------------------------------------------------------
    # Вкладка 1. «Куда выбросить?» — главный экран с поиском
    # ------------------------------------------------------------------
    def build_search_tab(self):
        tab = self.add_tab(t("tab_search"))
        tip_box = ttk.LabelFrame(tab, text=t("tip_of_day"), padding=6)
        tip_box.pack(fill="x")
        ttk.Label(tip_box, text=logic.get_daily_tip(), wraplength=900, font=FONT).pack(anchor="w")

        row = ttk.Frame(tab)
        row.pack(fill="x", pady=8)
        ttk.Label(row, text=t("search_label"), font=FONT_BOLD).pack(side="left")
        self.search_var = tk.StringVar()
        ttk.Entry(row, textvariable=self.search_var, width=40).pack(side="left", padx=8)
        # при каждом изменении текста обновляем список
        self.search_var.trace_add("write", lambda *args: self.update_search())

        body = ttk.Frame(tab)
        body.pack(fill="both", expand=True)
        self.build_item_list(body)
        self.build_item_card(body)
        self.build_add_item_row(tab)

    def build_item_list(self, body):
        left = ttk.Frame(body)
        left.pack(side="left", fill="y")
        scroll = ttk.Scrollbar(left)
        self.item_list = tk.Listbox(left, width=32, font=FONT, exportselection=False,
                                    yscrollcommand=scroll.set)
        scroll.config(command=self.item_list.yview)
        self.item_list.pack(side="left", fill="y")
        scroll.pack(side="left", fill="y")
        self.item_list.bind("<<ListboxSelect>>", self.on_item_selected)
        self.found_keys = []   # ключи предметов в том же порядке, что и в списке

    def build_item_card(self, body):
        self.card = tk.Frame(body, bg="#FFFFFF", padx=14, pady=14)
        self.card.pack(side="left", fill="both", expand=True, padx=(10, 0))
        self.card_title = tk.Label(self.card, text=t("card_pick_title"), font=FONT_BIG,
                                   bg="#FFFFFF", anchor="w")
        self.card_title.pack(fill="x")
        self.card_text = tk.Label(self.card, text=t("card_pick_text"), font=FONT, bg="#FFFFFF",
                                  justify="left", anchor="nw", wraplength=520)
        self.card_text.pack(fill="both", expand=True, pady=(8, 0))

    def build_add_item_row(self, tab):
        box = ttk.LabelFrame(tab, text=t("add_box"), padding=6)
        box.pack(fill="x", pady=(8, 0))
        self.new_item_category = tk.StringVar()
        ttk.Combobox(box, textvariable=self.new_item_category, values=self.category_names(),
                     state="readonly", width=30).pack(side="left")
        ttk.Button(box, text=t("btn_add_item"), command=self.add_custom_item).pack(
            side="left", padx=8)

    def set_card(self, title, text, color):
        """Перекрашивает карточку и показывает текст."""
        self.card.config(bg=color)
        self.card_title.config(text=title, bg=color)
        self.card_text.config(text=text, bg=color)

    def update_search(self):
        """Ищет предметы по тексту из строки поиска."""
        found = logic.search_items(self.search_var.get(), self.user["custom_items"])
        self.found_keys = [key for key, name in found]
        self.item_list.delete(0, "end")
        for key, name in found:
            self.item_list.insert("end", name.capitalize())
        if len(found) == 1:
            self.item_list.selection_set(0)
            self.show_item(self.found_keys[0])
        elif not found:
            self.set_card(t("not_found_title"), t("not_found_text"), "#FFFFFF")

    def on_item_selected(self, event):
        selection = self.item_list.curselection()
        if selection:
            self.show_item(self.found_keys[selection[0]])

    def show_item(self, key):
        """Показывает карточку предмета: категория, подготовка, куда нести, ошибка."""
        info = logic.get_item_info(key, self.user["custom_items"])
        if info is None:
            return
        category = info["category"]
        text = (t("card_category", name=data.category_name(category)) + "\n"
                + data.category_text(category, "status") + "\n\n"
                + t("card_how") + "\n" + info["how"] + "\n\n"
                + t("card_where") + "\n" + data.category_text(category, "where") + "\n\n"
                + t("card_mistake") + "\n" + info["mistake"])
        self.set_card(info["name"].capitalize(), text, data.CATEGORIES[category]["color"])

    def add_custom_item(self):
        category = self.category_from_name(self.new_item_category.get())
        try:
            logic.add_custom_item(self.user, self.search_var.get(), category)
        except ValueError as error:
            messagebox.showwarning(t("add_fail_title"), str(error))
            return
        self.save()
        self.update_search()
        messagebox.showinfo(t("done_title"), t("item_added"))

    # ------------------------------------------------------------------
    # Вкладка 2. Категории и частые ошибки
    # ------------------------------------------------------------------
    def build_categories_tab(self):
        tab = self.add_tab(t("tab_categories"))
        left = ttk.Frame(tab)
        left.pack(side="left", fill="y")
        # Последняя строка списка — «Частые ошибки» (ей соответствует ключ "mistakes")
        self.category_keys = data.CATEGORY_IDS + ["mistakes"]
        self.category_list = tk.Listbox(left, width=28, height=10, font=FONT,
                                        exportselection=False)
        for name in self.category_names() + [t("mistakes_title")]:
            self.category_list.insert("end", name)
        self.category_list.pack(fill="y")
        self.category_list.bind("<<ListboxSelect>>", lambda event: self.show_category_info())

        self.category_text = tk.Text(tab, wrap="word", font=FONT, padx=12, pady=12,
                                     state="disabled")
        self.category_text.pack(side="left", fill="both", expand=True, padx=(10, 0))
        self.category_text.tag_configure("title", font=FONT_BIG)
        self.category_text.tag_configure("heading", font=FONT_BOLD)
        self.category_list.selection_set(0)
        self.show_category_info()

    def add_section(self, widget, heading, body):
        """Добавляет в текстовое поле жирный заголовок и обычный текст."""
        widget.insert("end", heading + "\n", "heading")
        widget.insert("end", body + "\n\n")

    def show_category_info(self):
        selection = self.category_list.curselection()
        if not selection:
            return
        key = self.category_keys[selection[0]]
        widget = self.category_text
        widget.config(state="normal")
        widget.delete("1.0", "end")
        if key == "mistakes":
            self.fill_mistakes(widget)
        else:
            self.fill_category(widget, key)
        widget.config(state="disabled")

    def fill_category(self, widget, category):
        widget.config(bg=data.CATEGORIES[category]["color"])
        widget.insert("end", data.category_name(category) + " — "
                      + data.category_text(category, "status") + "\n\n", "title")
        self.add_section(widget, t("sec_can"), data.category_text(category, "can"))
        self.add_section(widget, t("sec_cannot"), data.category_text(category, "cannot"))
        self.add_section(widget, t("sec_prepare"), data.category_text(category, "prepare"))
        self.add_section(widget, t("sec_where"), data.category_text(category, "where"))
        examples = []
        for item_id in data.BUILTIN_ITEMS:
            info = data.localized_item(item_id)
            if info["category"] == category:
                examples.append(info["name"].capitalize())
        self.add_section(widget, t("sec_examples"), ", ".join(examples[:8]))

    def fill_mistakes(self, widget):
        widget.config(bg="#FFFFFF")
        widget.insert("end", t("mistakes_heading") + "\n\n", "title")
        for item_id in data.TRICKY_ITEMS:
            info = data.localized_item(item_id)
            heading = info["name"].capitalize() + " → " + data.category_name(info["category"])
            self.add_section(widget, heading, info["how"])

    # ------------------------------------------------------------------
    # Вкладка 3. Журнал сортировки
    # ------------------------------------------------------------------
    def build_journal_tab(self):
        tab = self.add_tab(t("tab_journal"))
        form = ttk.LabelFrame(tab, text=t("box_new"), padding=8)
        form.pack(fill="x")
        ttk.Label(form, text=t("lbl_type")).grid(row=0, column=0, sticky="w")
        self.journal_category = tk.StringVar()
        ttk.Combobox(form, textvariable=self.journal_category, values=self.category_names(),
                     state="readonly", width=28).grid(row=0, column=1, padx=6)
        ttk.Label(form, text=t("lbl_grams")).grid(row=0, column=2)
        self.journal_grams = tk.StringVar()
        ttk.Entry(form, textvariable=self.journal_grams, width=10).grid(row=0, column=3, padx=6)
        self.journal_recycled = tk.BooleanVar()
        ttk.Checkbutton(form, text=t("chk_recycled"), variable=self.journal_recycled).grid(
            row=1, column=0, columnspan=3, sticky="w", pady=6)
        ttk.Button(form, text=t("btn_add_record"), command=self.add_journal_record).grid(
            row=1, column=3)
        ttk.Label(form, text=t("weight_hint")).grid(row=2, column=0, columnspan=4, sticky="w")
        self.journal_status = ttk.Label(form, font=FONT_BOLD, foreground=GREEN)
        self.journal_status.grid(row=3, column=0, columnspan=4, sticky="w", pady=(6, 0))

        self.build_journal_table(tab)

    def build_journal_table(self, tab):
        table_box = ttk.Frame(tab)
        table_box.pack(fill="both", expand=True, pady=8)
        columns = ("date", "time", "category", "grams", "recycled", "points")
        titles = (t("col_date"), t("col_time"), t("col_category"),
                  t("col_grams"), t("col_recycled"), t("col_points"))
        widths = (100, 70, 230, 80, 110, 70)
        self.journal_table = ttk.Treeview(table_box, columns=columns, show="headings", height=12)
        for column, title, width in zip(columns, titles, widths):
            self.journal_table.heading(column, text=title)
            self.journal_table.column(column, width=width, anchor="center")
        scroll = ttk.Scrollbar(table_box, command=self.journal_table.yview)
        self.journal_table.config(yscrollcommand=scroll.set)
        self.journal_table.pack(side="left", fill="both", expand=True)
        scroll.pack(side="left", fill="y")
        ttk.Button(tab, text=t("btn_delete"), command=self.delete_journal_record).pack(anchor="e")

    def add_journal_record(self):
        category = self.category_from_name(self.journal_category.get())
        try:
            if category is None:
                raise ValueError(t("err_choose_type"))
            grams = logic.validate_grams(self.journal_grams.get())
        except ValueError as error:
            messagebox.showwarning(t("check_input_title"), str(error))
            return
        recycled = self.journal_recycled.get()
        if recycled and not data.CATEGORIES[category]["recyclable"]:
            messagebox.showinfo(t("hint_title"), t("non_recyclable_hint"))
            recycled = False
        record, new_achievements = logic.add_record(self.user, category, grams, recycled)
        self.save()
        self.journal_grams.set("")
        self.journal_recycled.set(False)
        self.refresh_all()
        self.journal_status.config(text=t("recorded", points=record["points"]))
        self.show_achievements(new_achievements)

    def delete_journal_record(self):
        selected = self.journal_table.selection()
        if not selected:
            messagebox.showinfo(t("delete_title"), t("delete_select"))
            return
        if messagebox.askyesno(t("delete_title"), t("delete_confirm")):
            logic.delete_record(self.user, int(selected[0]))
            self.save()
            self.refresh_all()

    def refresh_journal(self):
        self.journal_table.delete(*self.journal_table.get_children())
        for record in reversed(self.user["records"][-50:]):
            values = (record["date"], record["time"], data.category_name(record["category"]),
                      record["grams"], t("yes") if record["recycled"] else t("no"),
                      record["points"])
            self.journal_table.insert("", "end", iid=str(record["id"]), values=values)

    # ------------------------------------------------------------------
    # Вкладка 4. Тренажёр «Сортировщик»
    # ------------------------------------------------------------------
    def build_quiz_tab(self):
        tab = self.add_tab(t("tab_quiz"))
        ttk.Label(tab, text=t("quiz_question"), font=FONT_BIG).pack(pady=(10, 4))
        self.quiz_item_label = tk.Label(tab, font=("Segoe UI", 22, "bold"), fg=GREEN)
        self.quiz_item_label.pack(pady=6)

        grid = ttk.Frame(tab)
        grid.pack(pady=10)
        self.quiz_buttons = {}
        for index, category in enumerate(data.CATEGORY_IDS):
            button = tk.Button(grid, text=data.category_name(category), width=24, height=2,
                               font=FONT_BOLD, bg=data.CATEGORIES[category]["color"],
                               command=lambda c=category: self.answer_quiz(c))
            button.grid(row=index // 3, column=index % 3, padx=6, pady=6)
            self.quiz_buttons[category] = button

        self.quiz_result = tk.Label(tab, font=FONT, wraplength=900, justify="left")
        self.quiz_result.pack(pady=8)
        self.quiz_next = ttk.Button(tab, text=t("btn_next"), command=self.next_quiz_question)
        self.quiz_next.pack()
        self.quiz_stats = ttk.Label(tab, font=FONT)
        self.quiz_stats.pack(pady=12)

    def set_quiz_buttons(self, state):
        for button in self.quiz_buttons.values():
            button.config(state=state)

    def next_quiz_question(self):
        self.current_quiz_item = logic.pick_quiz_item(self.user["custom_items"],
                                                      self.current_quiz_item)
        info = logic.get_item_info(self.current_quiz_item, self.user["custom_items"])
        self.quiz_item_label.config(text=info["name"].capitalize())
        self.quiz_result.config(text="")
        self.set_quiz_buttons("normal")
        self.quiz_next.config(state="disabled")

    def answer_quiz(self, chosen):
        if self.current_quiz_item is None:
            return
        correct, earned, new_achievements = logic.answer_quiz(self.user, self.current_quiz_item,
                                                              chosen)
        info = logic.get_item_info(self.current_quiz_item, self.user["custom_items"])
        if correct:
            text = t("quiz_correct", points=earned, how=info["how"])
            self.quiz_result.config(text=text, fg=GREEN)
        else:
            text = t("quiz_wrong", category=data.category_name(info["category"]),
                     how=info["how"], mistake=info["mistake"])
            self.quiz_result.config(text=text, fg="#B71C1C")
        self.set_quiz_buttons("disabled")
        self.quiz_next.config(state="normal")
        self.save()
        self.refresh_all()
        self.show_achievements(new_achievements)

    def refresh_quiz_stats(self):
        quiz = self.user["quiz"]
        self.quiz_stats.config(text=t("quiz_stats", correct=quiz["correct"], wrong=quiz["wrong"],
                                      streak=quiz["streak"], best=quiz["best_streak"]))

    # ------------------------------------------------------------------
    # Вкладка 5. Статистика и экологический эффект
    # ------------------------------------------------------------------
    def build_stats_tab(self):
        tab = self.add_tab(t("tab_stats"))
        table = ttk.LabelFrame(tab, text=t("stats_box"), padding=8)
        table.pack(fill="x")
        self.stat_widgets = {}
        for row, category in enumerate(data.CATEGORY_IDS):
            tk.Label(table, text=data.category_name(category), width=26, anchor="w", font=FONT,
                     bg=data.CATEGORIES[category]["color"]).grid(row=row, column=0, padx=4, pady=2)
            bar = ttk.Progressbar(table, length=240, maximum=100)
            bar.grid(row=row, column=1, padx=6)
            label = ttk.Label(table, font=FONT)
            label.grid(row=row, column=2, sticky="w")
            self.stat_widgets[category] = (bar, label)

        self.stat_summary = ttk.Label(tab, font=FONT, justify="left", wraplength=950)
        self.stat_summary.pack(anchor="w", pady=8)

        chart_box = ttk.LabelFrame(tab, text=t("chart_title"), padding=6)
        chart_box.pack(fill="x")
        self.week_canvas = tk.Canvas(chart_box, width=720, height=170, bg="white",
                                     highlightthickness=0)
        self.week_canvas.pack()

    def refresh_stats(self):
        records = self.user["records"]
        by_category = logic.stats_by_category(records)
        for category, (bar, label) in self.stat_widgets.items():
            item = by_category[category]
            bar["value"] = item["percent"]
            if data.CATEGORIES[category]["recyclable"]:
                text = t("stat_row", total=item["total"], recycled=item["recycled"],
                         percent=item["percent"])
            else:
                text = t("stat_row_nr", total=item["total"])
            label.config(text=text)
        self.stat_summary.config(text=self.make_summary_text(records))
        self.draw_week_chart(records)

    def make_summary_text(self, records):
        total = logic.total_stats(records)
        if total["total"] == 0:
            return t("summary_empty")
        diverted, co2 = logic.calc_effect(records)
        return t("summary", total=total["total"], recycled=total["recycled"],
                 percent=total["percent"], nonrec=total["non_recyclable"],
                 nonrec_percent=total["non_recyclable_percent"],
                 top=data.category_name(total["top_category"]), diverted=diverted, co2=co2)

    def draw_week_chart(self, records):
        """Рисует столбики за 7 дней на Canvas."""
        canvas = self.week_canvas
        canvas.delete("all")
        days = logic.last_days(records)
        biggest = max([total for _, total, _ in days] + [1])
        for index, (label, total, recycled) in enumerate(days):
            x = 40 + index * 95
            total_height = 110 * total / biggest
            recycled_height = 110 * recycled / biggest
            canvas.create_rectangle(x, 130 - total_height, x + 50, 130, fill="#BDBDBD", outline="")
            canvas.create_rectangle(x, 130 - recycled_height, x + 50, 130, fill="#43A047",
                                    outline="")
            canvas.create_text(x + 25, 145, text=label, font=("Segoe UI", 10))
            canvas.create_text(x + 25, 122 - total_height, text=str(total), font=("Segoe UI", 9))

    # ------------------------------------------------------------------
    # Вкладка 6. Цель сокращения
    # ------------------------------------------------------------------
    def build_goal_tab(self):
        tab = self.add_tab(t("tab_goal"))
        ttk.Label(tab, font=FONT, wraplength=900, text=t("goal_intro")).pack(anchor="w")
        row = ttk.Frame(tab)
        row.pack(anchor="w", pady=10)
        ttk.Label(row, text=t("goal_limit_label"), font=FONT_BOLD).pack(side="left")
        self.goal_var = tk.StringVar()
        ttk.Entry(row, textvariable=self.goal_var, width=10).pack(side="left", padx=8)
        ttk.Button(row, text=t("btn_set_goal"), command=self.set_goal).pack(side="left")

        self.goal_bar = ttk.Progressbar(tab, length=520, maximum=100)
        self.goal_bar.pack(anchor="w", pady=8)
        self.goal_label = ttk.Label(tab, font=FONT_BOLD, wraplength=900, justify="left")
        self.goal_label.pack(anchor="w")

        ttk.Button(tab, text=t("btn_reduce"), command=self.show_reduce_tip).pack(
            anchor="w", pady=(16, 4))
        self.reduce_tip_label = ttk.Label(tab, font=FONT, wraplength=900, justify="left")
        self.reduce_tip_label.pack(anchor="w")

    def set_goal(self):
        try:
            logic.set_goal(self.user, self.goal_var.get())
        except ValueError as error:
            messagebox.showwarning(t("check_input_title"), str(error))
            return
        self.save()
        self.refresh_goal()

    def show_reduce_tip(self):
        self.reduce_tip_label.config(text=logic.random_tip("reduce"))

    def refresh_goal(self):
        progress = logic.goal_progress(self.user)
        self.goal_bar["value"] = min(progress["percent"], 100)
        if progress["limit"] == 0:
            self.goal_label.config(text=t("goal_none"))
        elif progress["used"] <= progress["limit"]:
            self.goal_label.config(text=t("goal_ok", used=progress["used"],
                                          limit=progress["limit"], percent=progress["percent"],
                                          left=progress["limit"] - progress["used"]))
        else:
            self.goal_label.config(text=t("goal_over", over=progress["used"] - progress["limit"]))

    # ------------------------------------------------------------------
    # Вкладка 7. Достижения
    # ------------------------------------------------------------------
    def build_achievements_tab(self):
        self.achievements_tab = self.add_tab(t("tab_achievements"))

    def refresh_achievements(self):
        for widget in self.achievements_tab.winfo_children():
            widget.destroy()
        for achievement in data.ACHIEVEMENTS:
            earned = achievement["id"] in self.user["achievements"]
            mark = "✔ " if earned else "○ "
            text = (mark + data.text(achievement["title"]) + " — "
                    + data.text(achievement["description"]))
            tk.Label(self.achievements_tab, text=text, anchor="w", justify="left",
                     wraplength=900, font=FONT_BOLD if earned else FONT, padx=10, pady=6,
                     bg="#C8E6C9" if earned else "#E0E0E0",
                     fg="black" if earned else "#616161").pack(fill="x", pady=3)

    # ------------------------------------------------------------------
    # Вкладка 8. Экосоветы
    # ------------------------------------------------------------------
    def build_tips_tab(self):
        tab = self.add_tab(t("tab_tips"))
        top = ttk.Frame(tab)
        top.pack(fill="x")
        ttk.Label(top, text=t("tips_theme_label"), font=FONT_BOLD).pack(side="left")
        # Словарь: название темы на текущем языке -> id темы (None = все темы)
        self.theme_ids = {t("tips_all"): None}
        for theme_id in data.THEME_IDS:
            self.theme_ids[t("theme_" + theme_id)] = theme_id
        self.tip_theme = tk.StringVar(value=t("tips_all"))
        combo = ttk.Combobox(top, textvariable=self.tip_theme, values=list(self.theme_ids),
                             state="readonly", width=22)
        combo.pack(side="left", padx=8)
        combo.bind("<<ComboboxSelected>>", lambda event: self.show_tips())
        ttk.Button(top, text=t("btn_random_tip"), command=self.show_random_tip).pack(side="left")

        self.random_tip_label = tk.Label(tab, font=FONT_BIG, fg=GREEN, wraplength=900,
                                         justify="left")
        self.random_tip_label.pack(anchor="w", pady=10)
        self.tips_text = tk.Text(tab, wrap="word", font=FONT, padx=10, pady=10, state="disabled")
        self.tips_text.pack(fill="both", expand=True)
        self.show_tips()

    def selected_theme(self):
        """id выбранной темы советов (None — все)."""
        return self.theme_ids.get(self.tip_theme.get())

    def show_random_tip(self):
        self.random_tip_label.config(text=logic.random_tip(self.selected_theme()))

    def show_tips(self):
        theme = self.selected_theme()
        self.tips_text.config(state="normal")
        self.tips_text.delete("1.0", "end")
        for tip_theme, tip in data.TIPS:
            if theme in (None, tip_theme):
                self.tips_text.insert("end", logic.format_tip(tip_theme, tip) + "\n\n")
        self.tips_text.config(state="disabled")