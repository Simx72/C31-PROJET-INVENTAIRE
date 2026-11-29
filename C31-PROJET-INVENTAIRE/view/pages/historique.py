from tkinter import Label
import tkinter as tk

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from controller import Controller


class Historique(tk.Frame):
    def __init__(self, parent: tk.Tk, controller: Controller):
        tk.Frame.__init__(self, parent)
        self.controller = controller

        # titre
        self.label_titre = tk.Label(self, text="Historique", font=("Arial", 20, "bold"))
        self.label_titre.pack(pady=(20, 10))

        # table
        self.table = tk.Frame(self)
        self.table.pack(fill="x")
        self.table.columnconfigure(0, pad=40)
        self.table.columnconfigure(1, pad=40)
        self.table.columnconfigure(2, pad=40)
        self.table.rowconfigure(0, pad=20)

        self.update_data()

    def clear_table(self):
        # Iterate through every widget inside the frame
        for widget in self.table.winfo_children():
            widget.destroy()  # deleting widget

    def update_data(self):
        print("Updating data of " + Historique.__name__)
        if __name__ == "__main__":
            print("Using test data")
            history = [
                {'return_Date': '10 janvier 2030', 'name': 'Apple bottom jeans', 'equipment': 'caméra_Cannon'},
                {'return_Date': '32 décembre 2026', 'name': 'Boots with the furr', 'equipment': 'ecran_LG'}
            ]
        else:
            history = self.controller.get_hisotyr_list()
        self.clear_table()
        # create headers
        #Label(self.table, text="UUID", font=("Arial", 16, "bold")).grid(row=0, column=0)
        Label(self.table, text="Date de retour", font=("Arial", 16, "bold")).grid(row=0, column=1)
        Label(self.table, text="Nom", font=("Arial", 16, "bold")).grid(row=0, column=2)
        Label(self.table, text="Equipement", font=("Arial", 16, "bold")).grid(row=0, column=3)
        # add rows
        for i, historique in enumerate(history):
            # uuid = historique["uuid"]
            # uuid_formatted = emprunteur["uuid"]
            return_date = historique["return_Date"]
            name = historique["name"]
            equipment = historique["equipment"]
            #status = "Étudiant" if historique["status"] == "student" else "Employé"
            print(f"Setting: '{return_date}' {name}, {equipment}")
            self.table.rowconfigure(i + 1, pad=10)
#            Label(self.table, text=uuid, font=("Arial", 10, ""), wraplength=120).grid(row=i + 1, column=0)
            Label(self.table, text=return_date, font=("Arial", 16, "")).grid(row=i + 1, column=1)
            Label(self.table, text=name, font=("Arial", 16, "")).grid(row=i + 1, column=2)
            Label(self.table, text=equipment, font=("Arial", 16, "")).grid(row=i + 1, column=3)


# tests
if __name__ == "__main__":
    root = tk.Tk()
    root.geometry("1200x800")
    # pyrefly: ignore[bad-argument-type]
    page = Historique(root, None)
    page.pack()
    tk.mainloop()