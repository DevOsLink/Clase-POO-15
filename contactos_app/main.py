import tkinter as tk
from ui.app_tkinter import AppContactosEventos


def main():
    root = tk.Tk()
    app = AppContactosEventos(root)
    root.mainloop()


if __name__ == "__main__":
    main()