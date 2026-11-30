import tkinter as tk
from view.widgets.headers import Heading1, Heading2, Heading3, SearchBar
from view.widgets.buttons import ConfirmationButton, CancelButton
from view.widgets.inputs import Input

from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from controller import Controller

class EmprunterEquipement (tk.Frame):
    def __init__(self, parent: tk.Tk, controller: Controller):
        self.parent = parent
        tk.Frame.__init__(self, parent)

        #headings
        heading1 = Heading1(self, "Gestion des équipements")
        heading1.pack()

        heading2 = Heading2(self, "Emprunt d'équipement")
        heading2.pack()

        heading3 = Heading3(self, "Information de l'emprunteur")
        heading3.pack()

        #borrow info
        self.nom_input = Input(self, "Nom : ")
        self.nom_input.pack()

        self.prenom_input = Input(self, "Prénom : ")
        self.prenom_input.pack()

        self.id_input = Input(self, "No. d'identifiant : ")
        self.id_input.pack()

        self.status_input = Input(self, "Status : ")
        self.status_input.pack()

        self.search_bar = SearchBar(self)
        self.search_bar.pack()

        self.date_input = Input(self,"Date de l'emprunt (JJ-MM-AAAA) :")
        self.date_input.pack()

        confirm_btn = ConfirmationButton(self,"Confirmer l'emprunt", command=lambda: print("Confirmé"))
        confirm_btn.pack()
        cancel_btn = CancelButton(self, "Annuler", command=lambda: print("Annulé"))
        cancel_btn.pack()




# Temporary test window
if __name__ == "__main__":
    root = tk.Tk()
    root.geometry("600x600")

    # pyrefly: ignore[bad-argument-type]
    view = EmprunterEquipement(root, None)

    root.mainloop()