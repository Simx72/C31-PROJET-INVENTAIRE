from tkinter import Label
import tkinter as tk

from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from controller import Controller

class Emprunteurs(tk.Frame):
    def __init__(self, parent: tk.Tk, controller: Controller):
        tk.Frame.__init__(self, parent)
        self.controller = controller

        # titre
        self.label_titre = tk.Label(self, text="Liste des emprunteurs enregistrés", font=("Arial", 20, "bold"))
        self.label_titre.pack(pady=(20, 10))

        #table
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
        print("Updating data of " + Emprunteurs.__name__)
        if __name__ == "__main__":
            print("Using test data")
            emprunteurs = [
                {'name': 'Test Étudiant', 'status': 'student', 'uuid': '4fddde22-4b52-4790-b43e-45b2d5a34b03'},
                {'name': 'Test Employé', 'status': 'staff', 'uuid': '9b255eaf-6e09-4789-9a08-52b9c08dd1be'}
            ]
        else:
            emprunteurs = self.controller.get_emprunteurs_list()
        self.clear_table()
        # create headers
        Label(self.table, text="UUID", font=("Arial", 16, "bold")).grid(row=0, column=0)
        Label(self.table, text="Nom", font=("Arial", 16, "bold")).grid(row=0, column=1)
        Label(self.table, text="Statut", font=("Arial", 16, "bold")).grid(row=0, column=2)
        # add rows
        for i, emprunteur in enumerate(emprunteurs):
            uuid = emprunteur["uuid"]
            uuid_formatted = emprunteur["uuid"]
            name = emprunteur["name"]
            status = "Étudiant" if emprunteur["status"] == "student" else "Employé"
            print(f"Setting: '{name}' {status} ({uuid})")
            self.table.rowconfigure(i + 1, pad=10)
            Label(self.table, text=uuid, font=("Arial", 10, ""), wraplength=120).grid(row=i + 1, column=0)
            Label(self.table, text=name, font=("Arial", 16, "")).grid(row=i + 1, column=1)
            Label(self.table, text=status, font=("Arial", 16, "")).grid(row=i + 1, column=2)
            




# tests
if __name__ == "__main__":
    root = tk.Tk()
    root.geometry("1200x800")
    # pyrefly: ignore[bad-argument-type]
    page = Emprunteurs(root, None)
    page.pack()
    tk.mainloop()