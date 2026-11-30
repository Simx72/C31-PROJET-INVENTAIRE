from view.widgets.input_select import InputSelect
from datetime import date
import tkinter as tk
from view.widgets.headers import Heading1, Heading2, Heading3, SearchBar
from view.widgets.buttons import ConfirmationButton, CancelButton
from view.widgets.inputs import Input

from typing import TYPE_CHECKING, ClassVar
if TYPE_CHECKING:
    from controller import Controller

class EmprunterEquipement (tk.Frame):

    id_equipement: ClassVar[str] = ""

    def __init__(self, parent: tk.Tk, controller: Controller):
        self.parent = parent
        self.controller = controller
        tk.Frame.__init__(self, parent)

        #headings
        heading1 = Heading1(self, "Gestion des équipements")
        heading1.pack()

        heading2 = Heading2(self, "Emprunt d'équipement")
        heading2.pack()

        heading3 = Heading3(self, "Information de l'emprunteur")
        heading3.pack()

        # CHOICE OF BORROWER
        emprunteurs = self.controller.get_emprunteurs_list()
        emprunteurs_dict: dict[str, str] = {}
        for emprunteur in emprunteurs:
            emprunteurs_dict[emprunteur["uuid"]] = emprunteur["name"] + " (" + emprunteur["status"] + ")" 
        self.select_borrower = InputSelect(self, emprunteurs_dict)
        self.select_borrower.pack()

        # error
        self.error_text = tk.StringVar()
        self.error_label = tk.Label(self, textvariable=self.error_text, fg="#EE1111")

        confirm_btn = ConfirmationButton(self,"Confirmer l'emprunt", command=lambda: self.confirmer())
        confirm_btn.pack()

        cancel_btn = CancelButton(self, "Annuler", command=lambda: controller.view.show_frame("Equipements"))
        cancel_btn.pack()
    
    choix: str = ""

    def confirmer(self):
        print("Confirmation de id: " + EmprunterEquipement.id_equipement)
        equipements = self.controller.get_equipements_list()
        equipement = equipements.get_row_by_uuid(EmprunterEquipement.id_equipement)
        
        if equipement["available"] == "0":
            self.error_text.set("L'équipement n'est pas disponible")
            return
        if self.select_borrower.choice == "":
            self.error_text.set("Selectionnez l'emprunteur")
            return

        self.controller.get_emprunts_list().insert_row({
            "date": date.today().isoformat(),
            "borrower_id": self.select_borrower.choice,
            "item_id": EmprunterEquipement.id_equipement
        })
        print("Added emprunt")
        

# Temporary test window
if __name__ == "__main__":
    root = tk.Tk()
    root.geometry("600x600")

    # pyrefly: ignore[bad-argument-type]
    view = EmprunterEquipement(root, None)

    root.mainloop()