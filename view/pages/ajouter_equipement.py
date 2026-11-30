import tkinter as tk
from view.widgets.headers import Heading1, Heading2, Heading3
from view.widgets.buttons import ConfirmationButton, CancelButton
from view.widgets.inputs import Input

from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from controller import Controller

class AjouterEquipement (tk.Frame):
    def __init__(self, parent: tk.Tk, controller: Controller):
        self.equip_parent = parent
        tk.Frame.__init__(self, parent)

        #titres
        heading1 = Heading1(self, "Gestion des équipements")
        heading1.pack()

        heading2 = Heading2(self, "Ajouter un équipement")
        heading2.pack()

        heading3 = Heading3(self, "Information de l'équipement")
        heading3.pack()

        #new equip infos
        self.equip_id_input = Input(self, "Identifiant unique : ")
        self.equip_id_input.pack()

        self.equip_name_input = Input(self, "Nom de l'équipement : ")
        self.equip_name_input.pack()

        self.category_input = Input(self, "Catégorie : ")
        self.category_input.pack()

        confirm_btn = ConfirmationButton(self, "Confirmer l'ajout", command=lambda: print("Confirmé"))
        confirm_btn.pack()
                
        cancel_btn = CancelButton(self, "Annuler" ,command=lambda: print("Annulé"))
        cancel_btn.pack()

# Temporary test window
if __name__ == "__main__":
    root = tk.Tk()
    root.geometry("600x600")

    # pyrefly: ignore[bad-argument-type]
    view = AjouterEquipement(root, None)

    root.mainloop()
