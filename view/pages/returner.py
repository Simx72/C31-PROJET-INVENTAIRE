import tkinter as tk
from view.widgets.headers import Heading1, Heading2, Heading3, Heading4, SearchBar
from view.widgets.buttons import ConfirmationButton, CancelButton
from view.widgets.inputs import Input

from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from controller import Controller

class Retourner(tk.Frame):
    def __init__(self, parent: tk.Tk, controller: Controller):
        self.parent = parent
        tk.Frame.__init__(self, parent)

        #info 
        heading1 = Heading1(self, "Gestion des équipements")
        heading1.pack()

        heading2 = Heading2(self, "Retour d'équipement")
        heading2.pack()

        heading3 = Heading3(self, "Information de l'emprunteur")
        heading3.pack()

        #select borrowing
        self.id_input = Input(self, "No. d'identifiant : ")
        self.id_input.pack()
        
        self.no_equip_input = Input(self, "No. d'équipement : ")
        self.no_equip_input.pack()

        heading4 = Heading4(self, "Pret sélectionné ")
        heading4.pack()

        equip_input = Input(self, "Équipement : ")
        equip_input.pack()
        
        self.borrower_input = Input(self, "Emprunteur : ")
        self.borrower_input.pack()
        
        self.return_date_input = Input(self, "Date de l'emprunt (jj/mm/aa) : ")
        self.return_date_input.pack()

        heading5 = Heading4(self, "Date du retour")
        heading5.pack()

        confirm_btn = ConfirmationButton(self, "Confirmer le retour", command=lambda: print("Confirmé"))
        confirm_btn.pack()
        
        cancel_btn = CancelButton(self, "Annuler" ,command=lambda: print("Annulé"))
        cancel_btn.pack()

# Temporary test window
if __name__ == "__main__":
    root = tk.Tk()
    root.geometry("600x600")

    # pyrefly: ignore[bad-argument-type]
    view = Retourner(root, None);

    root.mainloop()




