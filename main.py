"""Запуск EcoSort: заставка → язык → вход → программа."""
import tkinter as tk

import auth
import theme
from gui import EcoSortApp, LanguageScreen


def main():
    root = tk.Tk()
    root.title("EcoSort")
    theme.apply(root)

    def clear(size):
        for widget in root.winfo_children():
            widget.destroy()
        root.minsize(1, 1)
        root.geometry(size)

    def login():
        clear("480x700")
        auth.AuthScreen(root, start)

    def start():
        clear("1200x740")
        EcoSortApp(root, login)

    auth.splash(root, lambda: LanguageScreen(root, login))
    root.mainloop()


if __name__ == "__main__":
    main()
