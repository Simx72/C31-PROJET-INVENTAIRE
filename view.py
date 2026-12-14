#######################################
### NOTE COMMIT 2026-12-13 at 16:XX #######################
# Added colors
# Added pageAjouterClient in view (making it possible to go there, logic not done)
# visual finished (colors)
# visual background and foreground (intro to Tkinter pdf du prof)
# Need to put the search bar
# Still need to center but i'm done for the day
# Added date in pageEquipements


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
# Normal
BLACK = "#000000"
WHITE = "#ffffff"
RED = "#EE1111"
# Pale
PRIMARY_PALE = "#eee5f9"  # mauve
SECONDARY_PALE = "#f2fae6"  # vert
TRIAD_PALE = "#fdf4e6"  # jaune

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

# --------- FRENCH ERRORS ---------

FRENCH_ERRORS = {
    "UNKNOWN_ITEM": "L'équipement n'a pas été trouvé",
    "UNKNOWN_CLIENT": "L'emprunteur n'a pas été trouvé",
    "ITEM_NOT_AVAILABLE": "L'équipement n'est pas disponible",
    "CLIENT_NOT_ALLOWED": "L'emprunteur ne peut pas emprunter cet équipement",
    "MISSING_INFORMATION": "Veuillez remplir tous les champs.",
    "DUPLICATE_MATRICULE": "Ce matricule existe déjà.",
    "DUPLICATE_EMAIL": "Cette adresse courriel existe déjà."
}


# --------- WIDGETS ---------

class ConfirmationButton(tk.Frame):
    # pyrefly: ignore[implicit-any-parameter]
    def __init__(self, parent: tk.Frame, text: str, command):
        super().__init__(parent)

        self.confirm_button = tk.Button(
            self,
            text=text + " " + ICON_OK,
            command=command
        )
        self.confirm_button.pack()


class CancelButton(tk.Frame):
    # pyrefly: ignore[implicit-any-parameter]
    def __init__(self, parent: tk.Frame, text: str, command):
        super().__init__(parent)

        self.cancel_button = tk.Button(
            self,
            text=text + " " + ICON_CANCEL,
            command=command
        )
        self.cancel_button.pack()


# headers--------------

class Heading1(tk.Frame):
    def __init__(self, parent: tk.Frame, title: str, bg: str = SECONDARY_PALE, fg: str = ANALOG2):
        super().__init__(parent, bg=bg)

        # Main title
        self.title_label = tk.Label(self, text=title, font=("Arial", 20, "bold"), bg=bg, fg=fg)
        self.title_label.pack()


class Heading2(tk.Frame):
    def __init__(self, parent: tk.Frame, title: str, bg: str = SECONDARY_PALE, fg: str = ANALOG2):
        super().__init__(parent, bg=bg)

        self.heading2_label = tk.Label(self, text=title, font=("Arial", 11), bg=bg, fg=fg)
        self.heading2_label.pack()


class Heading3(tk.Frame):
    def __init__(self, parent: tk.Frame, title: str, bg: str = SECONDARY_PALE, fg: str = ANALOG2):
        super().__init__(parent, bg=bg)

        self.heading3_label = tk.Label(self, text=title, font=("Arial", 11), bg=bg, fg=fg)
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
        self.buttons: dict[str, tk.Button] = {}
        for key in options.keys():
            option = options[key]
            button = tk.Button(self, text=option, command=self.make_command(key))
            button.pack()
            self.buttons[key] = button

    def update_data(self, options: dict[str, str]):
        for button in self.buttons.values():
            button.destroy()
        self.buttons = dict()
        for key in options.keys():
            option = options[key]
            button = tk.Button(self, text=option, command=self.make_command(key))
            button.pack()
            self.buttons[key] = button

    def make_command(self, choice: str):
        def command():
            self.choice = choice
            # set all buttons gray
            for buttons in self.buttons.values():
                buttons.configure(bg="#ccc")
            # set choice white
            self.buttons[choice].configure(bg="#fff")

        return command


# ----- inputs 2.0

class Input(tk.Frame):
    def __init__(self, input_parent: tk.Frame, input_label: str):
        super().__init__(input_parent)

        self.input_label = tk.Label(self, text=input_label)
        self.input_entry = tk.Entry(self)

        self.input_label.grid(row=0, column=0)
        self.input_entry.grid(row=0, column=1)


class WidgetGoBackButton(tk.Button):
    def __init__(self, parent: tk.Frame, command):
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
        tk.Frame.__init__(self, parent, bg=PRIMARY_PALE)
        self.controller = controller
                                                        # bg = background (arriere-plan), fg = foreground (premier-plan)
        self.title = tk.Label(self, text="Menu principal", bg=PRIMARY_PALE, fg=PRIMARY, font=("Arial", 20, "bold"))
        self.title.pack()

        page_buttons: dict[str, str] = {
            "PageEquipements": f"Équipements {ICON_STOCK}",
            "PageEmprunteurs": f"Emprunteurs {ICON_CLIENTS}",
            "PageLogin": f"Déconnexion {ICON_CANCEL}",
        }

        for page_id, page_btn_name in page_buttons.items():
            btn = tk.Button(self, text=page_btn_name, command=self.make_btn_page_onclick(page_id),
                            bg=PRIMARY, fg=WHITE, font=("Arial", 12, "bold"), pady=6, padx=14,)
            btn.pack(pady=6) # spacing between buttons

    def make_btn_page_onclick(self, id: str):
        def btn_page_onclick():
            self.controller.view.show_frame(id)

        return btn_page_onclick


class PageEquipements(tk.Frame):
    def __init__(self, parent: tk.Tk, controller):
        tk.Frame.__init__(self, parent, bg=SECONDARY_PALE)
        self.controller = controller

        # Widget GoBackButton
        self.back_btn = WidgetGoBackButton(self, lambda: controller.view.show_frame("PageMenuPrincipal"))
        self.back_btn.autoplace()

        # titre
        self.label_titre = tk.Label(self, text="Gestion des équipements", font=("Arial", 20, "bold"), bg=SECONDARY_PALE, fg=ANALOG2)
        self.label_titre.pack(pady=(20, 10))

        # Actions
        # filter
        self.frame_actions = tk.Frame(self, bg=SECONDARY_PALE)
        self.frame_actions.pack()
        self.filter_borrowed = False
                                                        # intro a Tkinter pdf
        self.action_filter_borrowed_toggle = tk.Button( self.frame_actions, text=f"Filtrer les emprunteurs {ICON_FILTER}", font=("Arial", 11), command=self.filter_borrowed_toggle_command,
                                                        bg=TRIAD_PALE, fg=TRIAD2, activebackground=TRIAD2, activeforeground=WHITE)
        self.action_filter_borrowed_toggle.pack(side=tk.LEFT, padx=4)

        # add equipment                       # intro a Tkinter pdf
        self.action_add_equipment = tk.Button(self.frame_actions, text=f"Ajouter équipement {ICON_ADD}", font=("Arial", 11), command=lambda: self.controller.view.show_frame("PageAjouterEquipement"),
                                              bg=TRIAD_PALE, fg=TRIAD2, activebackground=TRIAD2, activeforeground=WHITE)
        self.action_add_equipment.pack(side=tk.LEFT, padx=4)


        # SCROLL BEHAVIOUR
        # create canvas
        self.canvas_for_scroll = tk.Canvas(self, width=250, height=300, bg=SECONDARY_PALE)
        self.canvas_for_scroll.pack(side="left", fill="both", expand=True)
        # create scrollbar
        scrollbar = tk.Scrollbar(self, orient="vertical", command=self.canvas_for_scroll.yview)
        scrollbar.pack(side="right", fill="y")
        # configure
        self.canvas_for_scroll.configure(yscrollcommand=scrollbar.set)

        # table
        self.table = tk.Frame(self.canvas_for_scroll, bg=SECONDARY_PALE)
        self.table.pack(fill="x")
        self.table.columnconfigure(0, pad=40)
        self.table.columnconfigure(1, pad=40)
        self.table.columnconfigure(2, pad=40)
        self.table.rowconfigure(0, pad=20)
        self.canvas_for_scroll.create_window((0, 0), window=self.table, anchor="nw")

        self.table.bind(
            "<Configure>",
            lambda e: self.canvas_for_scroll.configure(scrollregion=self.canvas_for_scroll.bbox("all"))
        )

        self.update_data()

    def filter_borrowed_toggle_command(self):
        self.filter_borrowed = not self.filter_borrowed
        self.update_data()

    def clear_table(self):
        # Iterate through every widget inside the frame
        for widget in self.table.winfo_children():
            widget.destroy()  # deleting widget

    def update_data(self):
        print("Updating data of " + PageEquipements.__name__)
        equipements = list(self.controller.get_equipements_list())
        equipements.reverse()
        
        # filters
        if self.filter_borrowed:
            equipements = [e for e in equipements if e["available"] == "0"]
        # update table
        self.clear_table()
        # create headers
        tk.Label(self.table, text="ID", font=("Arial", 16, "bold"), bg=SECONDARY_PALE, fg=ANALOG2).grid(row=0, column=0)
        tk.Label(self.table, text="Nom", font=("Arial", 16, "bold"), bg=SECONDARY_PALE, fg=ANALOG2).grid(row=0, column=1)
        tk.Label(self.table, text="Emprunter", font=("Arial", 16, "bold"), bg=SECONDARY_PALE, fg=ANALOG2).grid(row=0, column=2)
        tk.Label(self.table, text="Emprunteur", font=("Arial", 16, "bold"), bg=SECONDARY_PALE, fg=ANALOG2).grid(row=0, column=3)
        tk.Label(self.table, text="Date de l'emprunt", font=("Arial", 16, "bold"), bg=SECONDARY_PALE, fg=ANALOG2).grid(row=0,column=4)

        # add rows
        for i, emprunteur in enumerate(equipements):
            uuid = emprunteur["uuid"]
            item_id = emprunteur["id"]
            name = emprunteur["name"]
            self.table.rowconfigure(i + 1, pad=10)
            tk.Label(self.table, text=item_id, font=("Arial", 10, ""), bg=SECONDARY_PALE, fg=BLACK).grid(row=i + 1, column=0)
            tk.Label(self.table, text=name, font=("Arial", 12, ""), bg=SECONDARY_PALE, fg=ANALOG2).grid(row=i + 1, column=1)

            # if emprunter
            disponible = emprunteur["available"] == "1"

            if disponible:
                tk.Button(self.table, text="Emprunter", command=self.make_command_emprunter(uuid), bg=SECONDARY, fg=BLACK).grid(row=i + 1, column=2)
                supprimer_btn = ConfirmationButton(self.table, "Supprimer", command=self.make_command_supprimer(uuid))
                supprimer_btn.grid(row=i + 1, column=5)
            else:
                tk.Button(self.table, text="Retouner", command=self.make_command_retouner(uuid), bg=TRIAD_PALE, fg=TRIAD2).grid(row=i + 1, column=2)

                # show borrower
                client_id = emprunteur["borrower"]
                client_name = "x"
                if client_id != "":
                    client = self.controller.get_client_by_id(client_id)
                    client_name = client["first_name"] + " " + client["name"]
                    # show date of borrow
                    last_borrow = self.controller.get_last_borrow_info_of_item(uuid)
                    date_emprunt = datetime.datetime.fromisoformat(last_borrow["date"])
                    date_text = date_emprunt.strftime("%d/%m/%Y à %H:%M")
                    tk.Label(self.table, text=client_name, font=("Arial", 14), bg=SECONDARY_PALE, fg=TRIAD1).grid(row=i + 1, column=3)
                    tk.Label(self.table, text=date_text, font=("Arial", 14), bg=SECONDARY_PALE, fg=ANALOG2).grid(row=i + 1, column=4)


    def make_command_emprunter(self, uuid: str):
        def command():
            print(f"Start page {PageEmprunterEquipement.__name__} with item id {uuid}")
            PageEmprunterEquipement.item_id = uuid
            self.controller.view.show_frame("PageEmprunterEquipement")

        return command

    def make_command_retouner(self, uuid: str):
        def command():
            print(f"Start page {PageRetourner.__name__} with item id {uuid}")
            PageRetourner.item_id = uuid
            self.controller.view.show_frame("PageRetourner")

        return command

    def make_command_supprimer(self, item_uuid):
        def supprimer():
            success, message = self.controller.remove_equipement(item_uuid)
            print(message)

            if success:
                self.update_data()

        return supprimer


class PageEmprunteurs(tk.Frame):
    def __init__(self, parent: tk.Tk, controller):
        tk.Frame.__init__(self, parent, bg=PRIMARY_PALE)
        self.controller = controller

        # Widget GoBackButton
        self.back_btn = WidgetGoBackButton(self, lambda: controller.view.show_frame("PageMenuPrincipal"))
        self.back_btn.autoplace()

        # titre
        self.label_titre = tk.Label(self, text="Liste des emprunteurs enregistrés", font=("Arial", 20, "bold"), bg=PRIMARY_PALE, fg=PRIMARY)
        self.label_titre.pack(pady=(20, 10))

        # Actions
        # add client
        self.frame_actions = tk.Frame(self, bg=SECONDARY_PALE)
        self.frame_actions.pack()
        self.add_client = False
                                                        # intro a Tkinter pdf
        self.action_add_client_toggle = tk.Button( self.frame_actions, text=f"Ajouter un client {ICON_ADD}", font=("Arial", 11), command=lambda: controller.view.show_frame("PageAjouterClient"),
                                                   bg=PRIMARY, fg=WHITE, activebackground=ANALOG1, activeforeground=WHITE)
        self.action_add_client_toggle.pack(side=tk.LEFT, padx=4)

        # table
        self.table = tk.Frame(self, bg=PRIMARY_PALE)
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
        emprunteurs = self.controller.get_emprunteurs_list()
        self.clear_table()
        # create headers
        tk.Label(self.table, text="UUID", font=("Arial", 16, "bold"), bg=PRIMARY_PALE, fg=ANALOG2).grid(row=0, column=0)
        tk.Label(self.table, text="Nom", font=("Arial", 16, "bold"), bg=PRIMARY_PALE, fg=ANALOG2).grid(row=0, column=1)
        tk.Label(self.table, text="Email", font=("Arial", 16, "bold"), bg=PRIMARY_PALE, fg=ANALOG2).grid(row=0, column=2)
        tk.Label(self.table, text="Statut", font=("Arial", 16, "bold"), bg=PRIMARY_PALE, fg=ANALOG2).grid(row=0, column=3)
        # add rows
        for i, emprunteur in enumerate(emprunteurs):
            uuid = emprunteur["uuid"]
            nom_complet = emprunteur["first_name"] + " " + emprunteur["name"]
            status = "Étudiant" if emprunteur["status"] == "student" else "Employé"
            email = emprunteur["email"]
            self.table.rowconfigure(i + 1, pad=10)
            tk.Label(self.table, text=uuid, font=("Arial", 10, ""), bg=PRIMARY_PALE, fg=BLACK).grid(row=i + 1, column=0)
            tk.Label(self.table, text=nom_complet, font=("Arial", 16, ""), bg=PRIMARY_PALE, fg=BLACK).grid(row=i + 1, column=1)
            tk.Label(self.table, text=email, font=("Arial", 16, ""), bg=PRIMARY_PALE, fg=TRIAD2).grid(row=i + 1, column=2)
            tk.Label(self.table, text=status, font=("Arial", 16, ""), bg=PRIMARY_PALE, fg=ANALOG1).grid(row=i + 1, column=3)


class PageEmprunterEquipement(tk.Frame):
    item_id: str = ""

    def __init__(self, parent: tk.Tk, controller):
        self.parent = parent
        self.controller = controller
        tk.Frame.__init__(self, parent, bg=SECONDARY_PALE)

        # Widget GoBackButton
        self.back_btn = WidgetGoBackButton(self, lambda: controller.view.show_frame("PageEquipements"))
        self.back_btn.autoplace()

        # headings
        heading1 = Heading1(self, "Gestion des équipements", bg=SECONDARY_PALE, fg=ANALOG2)
        heading1.pack()

        heading2 = Heading2(self, "Emprunt d'équipement", bg=SECONDARY_PALE, fg=ANALOG2)
        heading2.pack(pady=(0, 10))

        heading3 = Heading3(self, "Choisir l'emprunteur:", bg=SECONDARY_PALE, fg=ANALOG2)
        heading3.pack(pady=(0, 4))

        # CHOICE OF BORROWER
        emprunteurs = self.controller.get_emprunteurs_list()
        emprunteurs_dict: dict[str, str] = {}
        for emprunteur in emprunteurs:
            status = "Personnel" if emprunteur["status"] == "staff" else "Étudiant"

            nom_complet = emprunteur["first_name"] + " " + emprunteur["name"]
            emprunteurs_dict[emprunteur["uuid"]] = nom_complet + " (" + status + ")"
        self.select_borrower = InputSelect(self, emprunteurs_dict)
        self.select_borrower.pack(pady=(0, 20))

        confirm_btn = ConfirmationButton(self, "Confirmer l'emprunt", command=lambda: self.confirmer())
        confirm_btn.pack()

        cancel_btn = CancelButton(self, "Annuler", command=lambda: self.annuler())
        cancel_btn.pack()

        # error
        self.error_text = tk.StringVar()
        self.error_label = tk.Label(self, textvariable=self.error_text, fg=RED, bg=SECONDARY_PALE)
        self.error_label.pack(pady=20)

    def update_data(self):
        emprunteurs = self.controller.get_emprunteurs_list()
        emprunteurs_dict: dict[str, str] = {}
        for emprunteur in emprunteurs:
            status = "Personnel" if emprunteur["status"] == "staff" else "Étudiant"
            
            nom_complet = emprunteur["first_name"] + " " + emprunteur["name"]
            emprunteurs_dict[emprunteur["uuid"]] = nom_complet + " (" + status + ")"
        self.select_borrower.update_data(emprunteurs_dict)

    def annuler(self):
        self.controller.view.show_frame("PageEquipements")
        self.error_text.set("")

    def confirmer(self):
        item_id = PageEmprunterEquipement.item_id
        client_id = self.select_borrower.choice
        print(f"Emprunter item ({item_id}) to client ({client_id})")
        if item_id == "":
            self.error_text.set("L'équipement n'a pas été choisi")
        elif client_id == "":
            self.error_text.set("L'emprunteur n'a pas été choisi")
        else:
            ok, err_id = self.controller.handle_borrow_item(item_id, client_id)
            if not ok:
                print(f"Emprunter ERROR: {err_id}")
                self.error_text.set(FRENCH_ERRORS[err_id])
            else:
                self.error_text.set("")
                self.controller.view.show_frame("PageEquipements")
                self.controller.view.frames["PageEquipements"].update_data()


class PageAjouterEquipement(tk.Frame):
    def __init__(self, parent: tk.Tk, controller):
        self.equip_parent = parent
        self.controller = controller
        tk.Frame.__init__(self, parent, bg=SECONDARY_PALE)

        # Widget GoBackButton
        self.back_btn = WidgetGoBackButton(self, lambda: controller.view.show_frame("PageEquipements"))
        self.back_btn.autoplace()

        # titres
        heading1 = Heading1(self, "Gestion des équipements", bg=SECONDARY_PALE, fg=ANALOG2)
        heading1.pack()

        heading2 = Heading2(self, "Ajouter un équipement", bg=SECONDARY_PALE, fg=ANALOG2)
        heading2.pack()

        heading3 = Heading3(self, "Information de l'équipement", bg=SECONDARY_PALE, fg=ANALOG2)
        heading3.pack()

        # new equip infos
        self.equip_id_input = Input(self, "Identifiant unique : ")
        self.equip_id_input.pack()

        self.equip_name_input = Input(self, "Nom de l'équipement : ")
        self.equip_name_input.pack()

        self.category_input = Input(self, "Catégorie : ")
        self.category_input.pack()

        confirm_btn = ConfirmationButton(self, "Confirmer l'ajout", command=self.confirmer)
        confirm_btn.pack()

        cancel_btn = CancelButton(self, "Annuler", command=lambda: controller.view.show_frame("PageEquipements"))
        cancel_btn.pack()

    def confirmer(self):
        equip_id = self.equip_id_input.input_entry.get().strip()
        equip_name = self.equip_name_input.input_entry.get().strip()
        category = self.category_input.input_entry.get().strip()

        success, message = self.controller.submit_ajouter_equipement(equip_id, equip_name, category)

        print(message)
        if success:
            self.controller.view.show_frame("PageEquipements")


class PageRetourner(tk.Frame):
    def __init__(self, parent: tk.Tk, controller):
        self.parent = parent
        self.controller = controller
        tk.Frame.__init__(self, parent, bg=SECONDARY_PALE)

        # Widget GoBackButton
        self.back_btn = WidgetGoBackButton(self, lambda: controller.view.show_frame("PageEquipements"))
        self.back_btn.autoplace()

        # info
        heading1 = Heading1(self, "Gestion des équipements", bg=SECONDARY_PALE, fg=ANALOG2)
        heading1.pack()

        heading2 = Heading2(self, "Retour d'équipement", bg=SECONDARY_PALE, fg=ANALOG2)
        heading2.pack()

        heading3 = Heading3(self, "Information de l'emprunteur", bg=SECONDARY_PALE, fg=ANALOG2)
        heading3.pack()

        confirm_btn = ConfirmationButton(self, "Confirmer le retour", command=self.confirmation)
        confirm_btn.pack()

        cancel_btn = CancelButton(self, "Annuler", command=self.cancel)
        cancel_btn.pack()

    def confirmation(self):
        self.controller.handle_item_return(PageRetourner.item_id)
        self.controller.view.show_frame("PageEquipements")
        self.controller.view.frames["PageEquipements"].update_data()

    def cancel(self):
        self.controller.view.show_frame("PageEquipements")


class PageAjouterClient(tk.Frame):
    def __init__(self, parent: tk.Tk, controller):
        self.parent = parent
        self.controller = controller
        tk.Frame.__init__(self, parent, bg=PRIMARY_PALE)

        # Widget GoBackButton
        self.back_btn = WidgetGoBackButton(self, lambda: controller.view.show_frame("PageMenuPrincipal"))
        self.back_btn.autoplace()

        # title
        heading1 = Heading1(self, "Ajouter un emprunteur", bg=PRIMARY_PALE, fg=PRIMARY)
        heading1.pack()

        heading3 = Heading3(self, "Status emprunteur", bg=PRIMARY_PALE, fg=PRIMARY)
        heading3.pack()

        # choose status
        self.status = tk.StringVar(value="Personnel")
        # to center
        frame_status = tk.Frame(self, bg=PRIMARY_PALE)
        frame_status.pack()
        for name in ["Personnel", "Étudiant"]:
            rb = tk.Radiobutton(frame_status, text=name, variable=self.status, value=name, bg=PRIMARY_PALE)
            rb.pack(anchor="w", padx=20)

        # information
        heading2 = Heading2(self, "Information de l'emprunteur", bg=PRIMARY_PALE, fg=PRIMARY)
        heading2.pack()

        self.borrower_name_input = Input(self, "Nom : ")
        self.borrower_name_input.pack()

        self.borrower_first_name_input = Input(self, "Prénom : ")
        self.borrower_first_name_input.pack()

        self.borrower_matricule_input = Input(self, "No. d'identifiant (matricule) : ")
        self.borrower_matricule_input.pack()

        self.borrower_email_input = Input(self, "Courriel : ")
        self.borrower_email_input.pack()

        confirm_btn = ConfirmationButton(self, "Ajouter l'emprunteur", command=self.confirmer)
        confirm_btn.pack()

        cancel_btn = CancelButton(self, "Annuler", command=self.annuler)
        cancel_btn.pack()

        # Error text
        self.error_text = tk.StringVar()
        self.label_error = tk.Label(self, textvariable=self.error_text, fg=RED, bg=PRIMARY_PALE)
        self.label_error.pack()

    def annuler(self):
        self.controller.view.show_frame("PageEmprunteurs")
        self.error_text.set("")

    def confirmer(self):
        name = self.borrower_name_input.input_entry.get().strip()
        first_name = self.borrower_first_name_input.input_entry.get().strip()
        matricule = self.borrower_matricule_input.input_entry.get().strip()
        email = self.borrower_email_input.input_entry.get().strip()
        status = self.status.get()

        ok, err_id = self.controller.submit_ajouter_emprunteur(
            name,
            first_name,
            matricule,
            email,
            status
        )

        if not ok:
            self.error_text.set(FRENCH_ERRORS.get(err_id, "Une erreur est survenue."))
            return

        self.error_text.set("")

        for champ in [
            self.borrower_name_input,
            self.borrower_first_name_input,
            self.borrower_matricule_input,
            self.borrower_email_input
        ]:
            champ.input_entry.delete(0, tk.END)

        self.controller.view.show_frame("PageEmprunteurs")
        self.controller.view.frames["PageEmprunteurs"].update_data()


class PageLogin(tk.Frame):
    # controller: Controller
    def __init__(self, parent: tk.Tk, controller):
        tk.Frame.__init__(self, parent, bg=PRIMARY_PALE)
        self.controller = controller

        # LOGIN

        # title
        self.label_titre = tk.Label(self, text=f"Connexion {ICON_LOCK}", font=("Arial", 20, "bold"), bg=PRIMARY_PALE, fg=PRIMARY)
        self.label_titre.pack(pady=(0, 15))

        # name
        self.label_name = tk.Label(self, text="Tapez votre nom d'utilisateur", bg=PRIMARY_PALE, fg=BLACK)
        self.label_name.pack()
        self.field_name = tk.Entry(self, width=25)
        self.field_name.pack(pady=(0, 8))

        # password
        self.label_password = tk.Label(self, text="Tapez votre mot de passe", bg=PRIMARY_PALE, fg=BLACK)
        self.label_password.pack()
        self.field_password = tk.Entry(self, width=25, show="*")
        self.field_password.pack(pady=(0, 15))

        self.bouton_connexion = tk.Button(self, text=f"Connexion {ICON_CONTINUE}", command=self.connexion,
            bg=PRIMARY, fg=WHITE, activebackground=ANALOG1, activeforeground=WHITE, padx=5, pady=5, font=("Arial", 12, "bold"))
        self.bouton_connexion.pack(pady=(0, 15))

        # Error text
        self.error_text = tk.StringVar()
        self.label_error = tk.Label(self, textvariable=self.error_text, fg=RED, bg=PRIMARY_PALE)
        self.label_error.pack()

    def connexion(self):
        # https://www.w3schools.com/python/ref_string_strip.asp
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


# --------- VIEW -----------

PAGES: tuple[type[tk.Frame], ...] = (
    PageLogin,
    PageMenuPrincipal,
    PageEquipements,
    PageEmprunteurs,
    PageAjouterEquipement,
    PageEmprunterEquipement,
    PageAjouterClient,
    PageRetourner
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
        self.show_frame("PageLogin")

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
        frame = self.frames[page_name]

        if hasattr(frame, "update_data"):
            frame.update_data()

        frame.tkraise()