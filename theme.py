"""Цвета, стили и боковая панель EcoSort."""
import tkinter as tk
from tkinter import ttk
import i18n

DARK, GREEN, LIGHT = "#164B35", "#2E8B57", "#DFF3E4"
BG, WHITE, BEIGE, TEXT = "#F4F8F4", "#FFFFFF", "#F2EBDD", "#26352C"
FONT = "Segoe UI"


def apply(root):
    root.configure(bg=BG)
    root.option_add("*Frame.background", BG)
    root.option_add("*Label.background", BG)
    root.option_add("*Label.foreground", TEXT)
    s = ttk.Style(root)
    s.theme_use("clam")
    s.configure(".", background=BG, foreground=TEXT, font=(FONT, 10),
                bordercolor=LIGHT, lightcolor=LIGHT, darkcolor=LIGHT)
    s.configure("TButton", background=GREEN, foreground=WHITE, padding=(14, 7), borderwidth=0)
    s.map("TButton", background=[("disabled", "#AFC4B6"), ("active", DARK)])
    s.configure("TEntry", fieldbackground=WHITE, padding=6)
    s.configure("TCombobox", fieldbackground=WHITE, padding=5)
    s.configure("Treeview", background=WHITE, fieldbackground=WHITE, rowheight=28)
    s.configure("Treeview.Heading", background=LIGHT, font=(FONT, 10, "bold"))
    s.map("Treeview", background=[("selected", GREEN)], foreground=[("selected", WHITE)])
    s.configure("TProgressbar", background=GREEN, troughcolor=LIGHT)
    s.configure("Side.TNotebook", borderwidth=0)
    s.layout("Side.TNotebook.Tab", [])   # вкладки скрыты, вместо них боковая панель


def sidebar(app, on_logout):
    """Добавляет главную страницу и боковую навигацию."""
    en = i18n._current_language == "en"
    book = app.notebook
    home = tk.Frame(book, padx=30, pady=24)
    book.insert(0, home, text="Home" if en else "Главная")
    hero = tk.Frame(home, bg=BEIGE, padx=26, pady=24)
    hero.pack(fill="x")
    tk.Label(hero, text="🌍 " + ("Small actions, big changes" if en else "Маленькие действия — большие изменения"),
             font=(FONT, 20, "bold"), bg=BEIGE, fg=DARK).pack(anchor="w")
    cards = tk.Frame(home)
    cards.pack(fill="x", pady=20)
    values = []
    titles = ("Points", "Journal entries", "Correct answers") if en else ("Баллы", "Записей в журнале", "Верных ответов")
    for column, title in enumerate(titles):
        card = tk.Frame(cards, bg=WHITE, padx=18, pady=16, highlightthickness=1, highlightbackground=LIGHT)
        card.grid(row=0, column=column, sticky="nsew", padx=6)
        cards.columnconfigure(column, weight=1, uniform="card")
        value = tk.Label(card, font=(FONT, 28, "bold"), bg=WHITE, fg=GREEN)
        value.pack()
        tk.Label(card, text=title, font=(FONT, 11), bg=WHITE).pack()
        values.append(value)

    bar = tk.Frame(app.root, bg=DARK, padx=10, pady=12)
    bar.pack(side="left", fill="y", before=book)
    buttons = []
    style = dict(bg=DARK, fg=WHITE, activebackground=GREEN, activeforeground=WHITE,
                 relief="flat", bd=0, anchor="w", padx=14, pady=9, font=(FONT, 11), cursor="hand2")
    for i, tab in enumerate(book.tabs()):
        button = tk.Button(bar, text=book.tab(tab, "text"), command=lambda i=i: book.select(i), **style)
        button.pack(fill="x", pady=2)
        buttons.append(button)
    tk.Button(bar, text="⎋ " + ("Log out" if en else "Выйти"), command=on_logout, **style).pack(side="bottom", fill="x")
    ttk.Button(home, text="♻ " + buttons[1]["text"], command=lambda: book.select(1)).pack(anchor="w", padx=6)

    def changed(event=None):
        current = book.index("current")
        for i, button in enumerate(buttons):
            button.config(bg=GREEN if i == current else DARK)
        for label, number in zip(values, (app.user["points"], len(app.user["records"]), app.user["quiz"]["correct"])):
            label.config(text=number)

    book.bind("<<NotebookTabChanged>>", changed)
    book.select(0)
    changed()
