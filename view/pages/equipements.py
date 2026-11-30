from view.pages.emprunter_equipement import EmprunterEquipement
import tkinter as tk

from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from controller import Controller

class Equipements(tk.Frame):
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
        self.table.rowconfigure(0, pad=20)
        
        self.update_data()
    
    def clear_table(self):
        # Iterate through every widget inside the frame
        for widget in self.table.winfo_children():
            widget.destroy()  # deleting widget

    def update_data(self):
        print("Updating data of " + Equipements.__name__)
        equipements = self.controller.get_equipements_list()
        self.clear_table()
        # create headers
        tk.Label(self.table, text="Nom", font=("Arial", 16, "bold")).grid(row=0, column=0)
        tk.Label(self.table, text="Emprunter", font=("Arial", 16, "bold")).grid(row=0, column=1)
        # add rows
        for i, emprunteur in enumerate(equipements):
            uuid = emprunteur["uuid"]
            name = emprunteur["name"]
            self.table.rowconfigure(i + 1, pad=10)
            tk.Label(self.table, text=name, font=("Arial", 10, ""), wraplength=120).grid(row=i + 1, column=0)
            tk.Button(self.table, text="Emprunter", command=self.make_command(uuid)).grid(row=i+1, column=1)

    def make_command(self, uuid: str):
        def le_command():
            EmprunterEquipement.id_equipement = uuid
            self.controller.view.show_frame("EmprunterEquipement")
        return le_command



# tests
if __name__ == "__main__":
    root = tk.Tk()
    root.geometry("1200x800")
    # pyrefly: ignore[bad-argument-type]
    page = Equipements(root, None)
    page.pack()
    tk.mainloop()