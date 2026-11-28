import tkinter as tk

from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from controller import Controller

class Historique(tk.Frame):
    def __init__(self, parent: tk.Tk, controller: Controller):
        tk.Frame.__init__(self, parent)

# tests
if __name__ == "__main__":
    root = tk.Tk()
    root.geometry("800x700")
    # pyrefly: ignore[bad-argument-type]
    page = Historique(root, None)
    page.pack()
    tk.mainloop()