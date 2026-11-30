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

        # STATUS
        self.status_frame = tk.Frame(self)
        self.status_label = tk.Label(self.status_frame)
        self.status_employe_btn = tk.Button(self.status_frame, bg="#FFFFFF", text="Employé", command=lambda: self.choisir("staff"))
        self.status_etudiant_btn = tk.Button(self.status_frame, bg="#FFFFFF", text="Étudiant", command=lambda: self.choisir("student"))
        self.status_label.grid(row=0, column=0)
        self.status_employe_btn.grid(row=0, column=1)
        self.status_etudiant_btn.grid(row=0, column=2)
        self.status_frame.pack()

        confirm_btn = ConfirmationButton(self,"Confirmer l'emprunt", command=lambda: self.confirmer())
        confirm_btn.pack()

        cancel_btn = CancelButton(self, "Annuler", command=lambda: controller.view.show_frame("Equipements"))
        cancel_btn.pack()
    
    choix: str = ""

    def choisir(self, type: str):
        if type == "staff" or type == "student":
            self.choix = type
            if type == "staff":
                self.status_employe_btn.config(bg="#DDDDDD")
                self.status_etudiant_btn.config(bg="#FFFFFF")
            else:
                self.status_employe_btn.config(bg="#FFFFFF")
                self.status_etudiant_btn.config(bg="#DDDDDD")
        else:
            print("Mauvais choix: " + type)
    
    def confirmer(self):
        print("Confirmation de id: " + EmprunterEquipement.id_equipement)

# Temporary test window
if __name__ == "__main__":
    root = tk.Tk()
    root.geometry("600x600")

    # pyrefly: ignore[bad-argument-type]
    view = EmprunterEquipement(root, None)

    root.mainloop()