import tkinter as tk

class InputSelect(tk.Frame):
    choice: str
    def __init__(self, parent: tk.Frame, options: dict[str, str]):
        tk.Frame.__init__(self, parent)
        self.choice = ""
        print(options)
        for key in options:
            option = options[key]
            tk.Button(self, text=option, command=self.make_command(key)).pack()

    def make_command(self, choice: str):
        def le_command():
            self.choice = choice
        return le_command