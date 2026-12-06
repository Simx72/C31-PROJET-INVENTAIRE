import tkinter as tk
from tkinter import font as tkfont
import datetime

# --------- COLORS ---------
# Pour les couleurs, on a utilisé :
# https://m2.material.io/design/color/the-color-system.html#tools-for-picking-colors
# Strong
PRIMARY = "#7e41da"
SECONDARY = "#9dda41"
ANALOG1 = "#af07cd"
ANALOG2 = "#3c48cf"
TRIAD1 = "#da419d"
TRIAD2 = "#da7e41"
# Pale
PRIMARY_PALE = "#eee5f9" # mauve
SECONDARY_PALE = "#f2fae6" # vert
TRIAD_PALE = "#fdf4e6" # jaune

# --------- ICONS -----------
ICON_GOBACK = "↩"
ICON_CONTINUE = "➤"
ICON_OK = "✔"
ICON_CANCEL = "✘"
ICON_LOCK = "🔐"
ICON_BORROW = "📤"
ICON_RETURN = "📥"
ICON_SEARCH = "🔍"
ICON_FILTER = "𜸈"
ICON_ADD = "✚"
ICON_REMOVE = "━"
ICON_FORM = "📝"
ICON_STOCK = "📦"
ICON_HISTORY = "📜"
ICON_CLIENTS = "👥"
ICON_PENALITY = "$"

# --------- WIDGETS ---------

class ConfirmationButton(tk.Frame):
    # pyrefly: ignore[implicit-any-parameter]
    def __init__(self, parent: tk.Frame, text: str, command ):
        super().__init__(parent)

        self.confirm_button = tk.Button(
            self,
            text=text + " " + ICON_OK,
            command=command
        )
        self.confirm_button.pack()

class CancelButton(tk.Frame):
    # pyrefly: ignore[implicit-any-parameter]
    def __init__(self, parent: tk.Frame, text: str, command ):
        super().__init__(parent)

        self.cancel_button = tk.Button(
            self,
            text=text + " " + ICON_CANCEL,
            command=command
        )
        self.cancel_button.pack()

# headers--------------

class Heading1(tk.Frame):
    def __init__(self, parent: tk.Frame, title: str):
        super().__init__(parent)

        # Main title
        self.title_label = tk.Label(self, text=title)
        self.title_label.pack()

        # Subtitle
        self.subtitle_label = tk.Label(self, text="")
        self.subtitle_label.pack()

class Heading2(tk.Frame):
    def __init__(self, parent: tk.Frame, title: str):
        super().__init__(parent)

        self.heading2_label = tk.Label(self, text=title)
        self.heading2_label.pack()

class Heading3(tk.Frame):
    def __init__(self, parent: tk.Frame, title: str):
        super().__init__(parent)

        self.heading3_label = tk.Label(self, text=title)
        self.heading3_label.pack()

class Heading4(tk.Frame):
    def __init__(self, parent: tk.Frame, title: str):
        super().__init__(parent)

        self.heading4_label = tk.Label(self, text=title)
        self.heading4_label.pack()

class SearchBar(tk.Frame):
    def __init__(self, parent: tk.Frame):
        super().__init__(parent)

        self.search_label = tk.Label(
            self,
            text="Rechercher un équipement"
        )
        self.search_label.pack()

        self.search_entry = tk.Entry(self)
        self.search_entry.pack()

        self.search_button = tk.Button(
            self,
            text="Rechercher"
        )
        self.search_button.pack()

# inputs --------------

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
    
# ----- inputs 2.0
    
class Input(tk.Frame):
    def __init__(self, input_parent: tk.Frame, input_label: str):
        super().__init__(input_parent)

        self.input_label = tk.Label(self, text=input_label)
        self.input_entry = tk.Entry(self)

        self.input_label.grid(row=0, column=0)
        self.input_entry.grid(row=0, column=1)

class WidgetGoBackButton(tk.Button):
    def __init__(self, parent: tk.Frame, command: function):
        tk.Button.__init__(
            self, 
            parent,
            text=ICON_GOBACK,
            command=command,
            bg=TRIAD_PALE, fg=TRIAD2,
            font=("Arial", 14, "bold"),
            border=2,
        )
    
    def autoplace(self):
        self.place(x=10, y=10, width=50, height=50)


# --------- PAGES ----------

class PageMenuPrincipal(tk.Frame):
    def __init__(self, parent: tk.Frame, controller):
        tk.Frame.__init__(self, parent)
        self.controller = controller

        self.title = tk.Label(self, text="Menu principal")
        self.title.pack()

        page_buttons: dict[str, str] = {
            "PageEquipements": f"Équipements {ICON_STOCK}",
            "PageHistorique": f"Historique {ICON_HISTORY}",
            "PageEmprunteurs": f"Emprunteurs {ICON_CLIENTS}",
            "PageLogin": f"Déconnexion {ICON_CANCEL}"
        }

        for page_id, page_btn_name in page_buttons.items():
            print(f"setting {page_id} : {page_btn_name}")
            btn = tk.Button(self, text=page_btn_name, command=self.make_btn_page_onclick(page_id))
            btn.pack()

    def make_btn_page_onclick(self, id: str):
        def btn_page_onclick():
            self.controller.view.show_frame(id)
        return btn_page_onclick

class PageHistorique(tk.Frame):
    def __init__(self, parent: tk.Tk, controller):
        tk.Frame.__init__(self, parent)
        self.controller = controller

        # Widget GoBackButton
        self.back_btn = WidgetGoBackButton(self, lambda: controller.view.show_frame("PageMenuPrincipal"))
        self.back_btn.autoplace()

        # titre
        self.label_titre = tk.Label(self, text="Liste des emprunteurs enregistrés", font=("Arial", 20, "bold"))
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
        print("Updating data of " + PageHistorique.__name__)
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
        tk.Label(self.table, text="UUID", font=("Arial", 16, "bold")).grid(row=0, column=0)
        tk.Label(self.table, text="Nom", font=("Arial", 16, "bold")).grid(row=0, column=1)
        tk.Label(self.table, text="Statut", font=("Arial", 16, "bold")).grid(row=0, column=2)
        # add rows
        for i, emprunteur in enumerate(emprunteurs):
            uuid = emprunteur["uuid"]
            uuid_formatted = emprunteur["uuid"]
            name = emprunteur["name"]
            status = "Étudiant" if emprunteur["status"] == "student" else "Employé"
            print(f"Setting: '{name}' {status} ({uuid})")
            self.table.rowconfigure(i + 1, pad=10)
            tk.Label(self.table, text=uuid, font=("Arial", 10, ""), wraplength=120).grid(row=i + 1, column=0)
            tk.Label(self.table, text=name, font=("Arial", 16, "")).grid(row=i + 1, column=1)
            tk.Label(self.table, text=status, font=("Arial", 16, "")).grid(row=i + 1, column=2)

class PageEquipements(tk.Frame):
    def __init__(self, parent: tk.Tk, controller):
        tk.Frame.__init__(self, parent)
        self.controller = controller

        # Widget GoBackButton
        self.back_btn = WidgetGoBackButton(self, lambda: controller.view.show_frame("PageMenuPrincipal"))
        self.back_btn.autoplace()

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
        print("Updating data of " + PageEquipements.__name__)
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
            PageEmprunterEquipement.id_equipement = uuid
            self.controller.view.show_frame("PageEmprunterEquipement")
        return le_command

class PageEmprunteurs(tk.Frame):
    def __init__(self, parent: tk.Tk, controller):
        tk.Frame.__init__(self, parent)
        self.controller = controller

        # Widget GoBackButton
        self.back_btn = WidgetGoBackButton(self, lambda: controller.view.show_frame("PageMenuPrincipal"))
        self.back_btn.autoplace()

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
        print("Updating data of " + PageEmprunteurs.__name__)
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
        tk.Label(self.table, text="UUID", font=("Arial", 16, "bold")).grid(row=0, column=0)
        tk.Label(self.table, text="Nom", font=("Arial", 16, "bold")).grid(row=0, column=1)
        tk.Label(self.table, text="Statut", font=("Arial", 16, "bold")).grid(row=0, column=2)
        # add rows
        for i, emprunteur in enumerate(emprunteurs):
            uuid = emprunteur["uuid"]
            uuid_formatted = emprunteur["uuid"]
            name = emprunteur["name"]
            status = "Étudiant" if emprunteur["status"] == "student" else "Employé"
            # print(f"Setting: '{name}' {status} ({uuid})")
            self.table.rowconfigure(i + 1, pad=10)
            tk.Label(self.table, text=uuid, font=("Arial", 10, ""), wraplength=120).grid(row=i + 1, column=0)
            tk.Label(self.table, text=name, font=("Arial", 16, "")).grid(row=i + 1, column=1)
            tk.Label(self.table, text=status, font=("Arial", 16, "")).grid(row=i + 1, column=2)
        
class PageEmprunterEquipement (tk.Frame):

    id_equipement: str = ""

    def __init__(self, parent: tk.Tk, controller):
        self.parent = parent
        self.controller = controller
        tk.Frame.__init__(self, parent)

        # Widget GoBackButton
        self.back_btn = WidgetGoBackButton(self, lambda: controller.view.show_frame("PageMenuPrincipal"))
        self.back_btn.autoplace()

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

        cancel_btn = CancelButton(self, "Annuler", command=lambda: controller.view.show_frame("PageEquipements"))
        cancel_btn.pack()
    
    choix: str = ""

    def confirmer(self):
        print("Confirmation de id: " + PageEmprunterEquipement.id_equipement)
        equipements = self.controller.get_equipements_list()
        equipement = equipements.get_row_by_uuid(PageEmprunterEquipement.id_equipement)
        
        if equipement["available"] == "0":
            self.error_text.set("L'équipement n'est pas disponible")
            return
        if self.select_borrower.choice == "":
            self.error_text.set("Selectionnez l'emprunteur")
            return

        self.controller.get_emprunts_list().insert_row({
            "date": datetime.datetime.today().isoformat(),
            "borrower_id": self.select_borrower.choice,
            "item_id": PageEmprunterEquipement.id_equipement
        })
        print("Added emprunt")

class PageAjouterEquipement (tk.Frame):
    def __init__(self, parent: tk.Tk, controller):
        self.equip_parent = parent
        tk.Frame.__init__(self, parent)

        # Widget GoBackButton
        self.back_btn = WidgetGoBackButton(self, lambda: controller.view.show_frame("PageEquipements"))
        self.back_btn.autoplace()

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

class PageRetourner(tk.Frame):
    def __init__(self, parent: tk.Tk, controller):
        self.parent = parent
        tk.Frame.__init__(self, parent)

        # Widget GoBackButton
        self.back_btn = WidgetGoBackButton(self, lambda: controller.view.show_frame("PageMenuPrincipal"))
        self.back_btn.autoplace()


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

class PageLogin(tk.Frame):
    #controller: Controller
    def __init__(self, parent: tk.Tk, controller):
        tk.Frame.__init__(self, parent)
        self.controller = controller

        # LOGIN

        # title
        self.label_titre = tk.Label(self, text=f"Connexion {ICON_LOCK}", font=("Arial", 16, "bold"))
        self.label_titre.pack(pady=(0, 15))

        # name
        self.label_name = tk.Label(self, text="Tapez votre nom d'utilisateur")
        self.label_name.pack()
        self.field_name = tk.Entry(self, width=25)
        self.field_name.pack(pady=(0, 8))

        # password
        self.label_password = tk.Label(self, text="Tapez votre mot de passe")
        self.label_password.pack()
        self.field_password = tk.Entry(self, width=25, show="*")
        self.field_password.pack(pady=(0, 15))

        self.bouton_connexion = tk.Button(self, text=f"Connexion {ICON_CONTINUE}", command=self.connexion)
        self.bouton_connexion.pack(pady=(0, 15))

        # Error text
        self.error_text = tk.StringVar()
        self.label_error = tk.Label(self, textvariable=self.error_text, fg="#EE1111")
        self.label_error.pack()

    def connexion(self):
        #https://www.w3schools.com/python/ref_string_strip.asp
        username = self.field_name.get().strip()
        password = self.field_password.get().strip()

        is_valid = self.controller.handle_connection(username, password)

        if is_valid:
            # remove username if valid
            self.field_name.delete(0, tk.END)
            # empty error text
            self.error_text.set("")
        else:
            # show invalid
            self.error_text.set("Le nom d'utilisateur ou le mot de passe est incorrect")
        # remove password regardless
        self.field_password.delete(0, tk.END)

class PagePenalite(tk.Frame):
    def __init__(self, parent: tk.Tk, controller):
        self.parent = parent
        tk.Frame.__init__(self, parent)

        # Widget GoBackButton
        self.back_btn = WidgetGoBackButton(self, lambda: controller.view.show_frame("PageMenuPrincipal"))
        self.back_btn.autoplace()

        #table (a voir)
        self.table = tk.Frame(self)
        self.table.pack(fill="x")
        self.table.columnconfigure(0, pad=40)
        self.table.columnconfigure(1, pad=40)
        self.table.columnconfigure(2, pad=40)
        self.table.rowconfigure(0, pad=20)

        # title
        self.label_titre = tk.Label(self, text=f"Pénalité {ICON_PENALITY}", font=("Arial", 16, "bold"))
        self.label_titre.pack(pady=(0, 15))

        # last name
        self.label_lastname_penality = tk.Label(self, text="Nom")
        self.label_lastname_penality.pack()
        self.field_lastname_penality = tk.Entry(self, width=25)
        self.field_lastname_penality.pack(pady=(0, 8))

        # first name
        self.label_firstname_penality = tk.Label(self, text="Prenom")
        self.label_firstname_penality.pack()
        self.field_firstname_penality = tk.Entry(self, width=25)
        self.field_firstname_penality.pack(pady=(0, 15))

        # uuid (optionnel?)
        self.label_uuid_penality = tk.Label(self, text="Matricule du client")
        self.label_uuid_penality.pack()
        self.field_uuid_penality = tk.Entry(self, width=25)
        self.field_uuid_penality.pack(pady=(0, 15))

        # email
        self.label_uuid_penality = tk.Label(self, text="Courriel du client")
        self.label_uuid_penality.pack()
        self.field_uuid_penality = tk.Entry(self, width=25)
        self.field_uuid_penality.pack(pady=(0, 15))

        #### equipement => missing return date or late
        # id equipement
        self.label_id_equipement = tk.Label(self, text="Code de l'équipement")
        self.label_id_equipement.pack()
        self.field_id_equipement = tk.Entry(self, width=25)
        self.field_id_equipement.pack(pady=(0, 15))

        # name equipement
        self.label_name_equipement = tk.Label(self, text="Code de l'équipement")
        self.label_name_equipement.pack()
        self.field_name_equipement = tk.Entry(self, width=25)
        self.field_name_equipement.pack(pady=(0, 15))








# --------- VIEW -----------

PAGES: tuple[type[tk.Frame], ...] = (
    PageLogin,
    PageMenuPrincipal,
    PageEquipements,
    PageHistorique,
    PageEmprunteurs,
    PageAjouterEquipement,
    PageEmprunterEquipement,
    PageRetourner,
    PagePenalite
)

class View(tk.Tk):
    container: tk.Frame
    frames: dict[str, tk.Frame]

    def __init__(self, controller):
        tk.Tk.__init__(self)
        
        self.controller = controller

        self.geometry("1200x800")

        # Source - https://stackoverflow.com/a/7557028
        # Posted by Bryan Oakley, modified by community. See post 'Timeline' for change history
        # Retrieved 2026-11-19, License - CC BY-SA 4.0

        self.title_font = tkfont.Font(family='Helvetica', size=18, weight="bold", slant="italic")
        # the container is where we'll stack a bunch of frames
        # on top of each other, then the one we want visible
        # will be raised above the others
        self.container = tk.Frame(self)
        self.container.pack(side="top", fill="both", expand=True)
        self.container.grid_rowconfigure(0, weight=1)
        self.container.grid_columnconfigure(0, weight=1)

        if len(PAGES) == 0:
            print("Error: PAGES is empty.")
            exit(1)

        self.frames = {}
        self.set_frames(PAGES)
        self.show_frame(PAGES[0].__name__)

    def set_frames(self, frames: tuple[type[tk.Frame], ...]):
        for F in frames:
            page_name = F.__name__
            # pyrefly: ignore[unexpected-keyword]
            frame = F(parent=self.container, controller=self.controller)
            self.frames[page_name] = frame

            # put all of the pages in the same location;
            # the one on the top of the stacking order
            # will be the one that is visible.
            frame.grid(row=0, column=0, sticky="nsew")


    def show_frame(self, page_name: str):
        '''Show a frame for the given page name'''
        self.frames[page_name].tkraise()
    