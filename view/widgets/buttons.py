import tkinter as tk

class ConfirmationButton(tk.Frame):
    # pyrefly: ignore[implicit-any-parameter]
    def __init__(self, parent: tk.Frame, text: str, command ):
        super().__init__(parent)

        self.confirm_button = tk.Button(
            self,
            text=text,
            command=command
        )
        self.confirm_button.pack()

class CancelButton(tk.Frame):
    # pyrefly: ignore[implicit-any-parameter]
    def __init__(self, parent: tk.Frame, text: str, command ):
        super().__init__(parent)

        self.cancel_button = tk.Button(
            self,
            text=text,
            command=command
        )
        self.cancel_button.pack()



