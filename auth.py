"""Заставка, регистрация и вход. Пароли хранятся только как PBKDF2-хеш с солью."""
import hashlib
import hmac
import json
import os
import secrets
import shutil
import tkinter as tk
from tkinter import messagebox, ttk

import i18n
import storage
from theme import DARK, GREEN, LIGHT, BG, WHITE, FONT

ACCOUNTS = os.path.join(storage.BASE_DIR, "accounts.json")
USERS = os.path.join(storage.BASE_DIR, "users")
LEGACY = os.path.join(storage.BASE_DIR, "user_data.json")


def L(ru, en):
    return en if i18n._current_language == "en" else ru


def load_accounts():
    if not os.path.exists(ACCOUNTS):
        return {}
    with open(ACCOUNTS, encoding="utf-8") as file:
        accounts = json.load(file)
    if not isinstance(accounts, dict):
        raise ValueError("accounts.json")
    return accounts


def hash_password(password, salt):
    return hashlib.pbkdf2_hmac("sha256", password.encode(), bytes.fromhex(salt), 200_000).hex()


def use_account(uid):
    """Направляет storage.py в личный файл пользователя."""
    storage.DATA_FILE = os.path.join(USERS, uid + ".json")
    storage.BACKUP_FILE = os.path.join(USERS, uid + ".backup.json")


def register(name, login, password, repeat):
    """Создаёт аккаунт. Возвращает текст ошибки или пустую строку."""
    name, login = name.strip(), login.strip().lower()
    if not (name and login and password.strip() and repeat):
        return L("Заполните все поля.", "Fill in all fields.")
    if len(password) < 8:
        return L("Пароль — минимум 8 символов.", "Password needs at least 8 characters.")
    if password != repeat:
        return L("Пароли не совпадают.", "Passwords do not match.")
    accounts = load_accounts()
    if login in accounts:
        return L("Такой логин уже занят.", "This login is taken.")
    uid, salt = secrets.token_hex(8), secrets.token_hex(16)
    os.makedirs(USERS, exist_ok=True)
    use_account(uid)
    if not accounts and os.path.exists(LEGACY):   # старый прогресс — первому аккаунту
        shutil.copy2(LEGACY, storage.DATA_FILE)
    user, _ = storage.load_user_data()
    user["name"] = name[:30]
    error = storage.save_user_data(user)
    if error:
        return error
    accounts[login] = {"id": uid, "salt": salt, "hash": hash_password(password, salt)}
    with open(ACCOUNTS + ".tmp", "w", encoding="utf-8") as file:
        json.dump(accounts, file, ensure_ascii=False, indent=2)
    os.replace(ACCOUNTS + ".tmp", ACCOUNTS)
    return ""


def planet(c, x, y, r):
    c.create_oval(x - r * 1.2, y - r * 1.2, x + r * 1.2, y + r * 1.2, fill=LIGHT, outline="")
    c.create_oval(x - r, y - r, x + r, y + r, fill=GREEN, outline="")
    for points in ((-.7, -.4, -.2, -.8, .2, -.4, -.2, 0, -.5, .1), (.1, .2, .7, 0, .6, .5, .2, .7)):
        c.create_polygon([(x if i % 2 == 0 else y) + v * r for i, v in enumerate(points)],
                         smooth=True, fill="#9BCB8C", outline="")
    for side in (-1, 1):   # листья
        leaf = (.6, .9, .8, .3, 1.5, .2, 1.2, .8)
        c.create_polygon([x + side * v * r if i % 2 == 0 else y + v * r for i, v in enumerate(leaf)],
                         smooth=True, fill=DARK, outline="")


def splash(root, done):
    root.geometry("480x640")
    root.attributes("-alpha", 0.0)
    c = tk.Canvas(root, bg=BG, highlightthickness=0)
    c.pack(fill="both", expand=True)
    planet(c, 240, 190, 105)
    for y, text, size in ((380, "♻ EcoSort", 32), (435, "Маленькие действия — большие изменения", 13),
                          (465, "Умная сортировка отходов", 11)):
        c.create_text(240, y, text=text, font=(FONT, size, "bold" if size > 11 else "normal"), fill=DARK)
    c.create_rectangle(100, 520, 380, 528, fill=LIGHT, outline="")
    bar = c.create_rectangle(100, 520, 100, 528, fill=GREEN, outline="")

    def step(i=0):
        root.attributes("-alpha", min(1.0, i / 20))
        c.coords(bar, 100, 520, 100 + 280 * i / 60, 528)
        if i < 60:
            root.after(35, step, i + 1)
        else:
            c.destroy()
            done()

    step()


class AuthScreen:
    def __init__(self, root, on_success):
        self.root, self.done, self.frame = root, on_success, None
        self.show(False)

    def show(self, registering):
        if self.frame:
            self.frame.destroy()
        self.frame = tk.Frame(self.root)
        self.frame.pack(fill="both", expand=True)
        art = tk.Canvas(self.frame, width=200, height=130, bg=BG, highlightthickness=0)
        art.pack(pady=(10, 0))
        planet(art, 100, 62, 45)
        tk.Label(self.frame, text="♻ EcoSort", font=(FONT, 14, "bold"), fg=GREEN).pack()
        title = L("Создать аккаунт", "Create account") if registering else L("Добро пожаловать!", "Welcome!")
        tk.Label(self.frame, text=title, font=(FONT, 19, "bold"), fg=DARK).pack(pady=4)
        card = tk.Frame(self.frame, bg=WHITE, padx=28, pady=14, highlightthickness=1, highlightbackground=LIGHT)
        card.pack()
        labels = [L("Логин", "Login"), L("Пароль", "Password")]
        if registering:
            labels = [L("Имя пользователя", "Your name")] + labels + [L("Повтор пароля", "Repeat password")]
        entries, secret = [], []
        for label in labels:
            tk.Label(card, text=label, bg=WHITE, font=(FONT, 10)).pack(anchor="w")
            entry = ttk.Entry(card, width=32, font=(FONT, 11))
            entry.pack(pady=(0, 6))
            entries.append(entry)
            if label in (L("Пароль", "Password"), L("Повтор пароля", "Repeat password")):
                entry.config(show="•")
                secret.append(entry)
        visible = tk.BooleanVar()
        tk.Checkbutton(card, text=L("Показать пароль", "Show password"), variable=visible, bg=WHITE,
                       command=lambda: [e.config(show="" if visible.get() else "•") for e in secret]).pack(anchor="w")
        error = tk.Label(card, bg=WHITE, fg="#A23B2A", wraplength=270)
        error.pack()

        def submit(event=None):
            values = [e.get() for e in entries]
            try:
                if registering:
                    message = register(*values)
                    if not message:
                        messagebox.showinfo("EcoSort", L("Аккаунт создан. Теперь войдите.", "Account created. Now log in."))
                        self.show(False)
                        return
                else:
                    account = load_accounts().get(values[0].strip().lower())
                    ok = account and hmac.compare_digest(account["hash"], hash_password(values[1], account["salt"]))
                    message = "" if ok else L("Неверный логин или пароль.", "Wrong login or password.")
                    if ok:
                        use_account(account["id"])
            except (OSError, ValueError, KeyError) as problem:
                message = L("Не удалось открыть данные аккаунтов: ", "Cannot open account data: ") + str(problem)
            if message:
                error.config(text=message)
                return
            self.root.unbind("<Return>")
            self.done()

        ttk.Button(card, text=L("Создать аккаунт", "Create account") if registering else L("Войти", "Log in"),
                   command=submit).pack(fill="x")
        link = tk.Label(card, bg=WHITE, fg=GREEN, cursor="hand2", font=(FONT, 10, "underline"),
                        text=L("← Вернуться ко входу", "← Back to log in") if registering
                        else L("Нет аккаунта? Зарегистрироваться", "No account? Sign up"))
        link.pack(pady=(8, 0))
        link.bind("<Button-1>", lambda event: self.show(not registering))
        self.root.bind("<Return>", submit)
        entries[0].focus_set()
