from model import Model, Table
from view import View
from datetime import datetime


class Controller:
    # Properties - hints
    model: Model
    view: View

    def __init__(self):
        # Properties definitions
        self.model = Model()
        self.view = View(controller=self)
        # Start app
        self.view.mainloop()

    def handle_connection(self, username: str, password: str) -> bool:
        # validate credentials
        is_valid = self.model.validate_credentials(username, password)
        print("login was valid ? ", is_valid)
        # change page
        if is_valid:
            self.view.show_frame("PageMenuPrincipal")
        # return
        return is_valid

    def handle_borrow_item(self, item_id: str, client_id: str) -> tuple[bool, str]:
        # get item
        if not self.model.db.items.exists(item_id):
            return (False, "UNKNOWN_ITEM")
        item = self.model.db.items.get_row_by_uuid(item_id)
        # get client
        if not self.model.db.clients.exists(client_id):
            return (False, "UNKNOWN_CLIENT")
        client = self.model.db.clients.get_row_by_uuid(client_id)
        # check item is available
        is_item_available = item["available"] == "1"
        if not is_item_available:
            return (False, "ITEM_NOT_AVAILABLE")
        # check client is not banned
        client = self.model.db.clients.get_row_by_uuid(client_id)
        is_client_allowed = client["banned"] == "0"
        if not is_client_allowed:
            return (False, "CLIENT_NOT_ALLOWED")
        # add to borrow table
        self.model.db.borrows.insert_row({
            "date": datetime.now().isoformat(),
            "client_id": client_id,
            "item_id": item_id,
            "seconds": ""  # could be used to set the time that this item will be borrowed for
        })
        # set item unavailable
        self.model.db.items.modify_row(item_id, {
            "available": "0",
            "borrower": client_id
        })
        # all ok
        return (True, "")

    def handle_item_return(self, item_id):
        # get item
        if not self.model.db.items.exists(item_id):
            return (False, "UNKNOWN_ITEM")
        item = self.model.db.items.get_row_by_uuid(item_id)
        print(f"retour de l'item = {item}")
        self.model.db.items.modify_row(item_id, {
            "available": "1",
            "borrower": ""
        })

    def submit_ajouter_emprunteur(self, name: str, first_name: str, matricule: str, email: str, status: str) -> tuple[bool, str]:
        name = name.strip()
        first_name = first_name.strip()
        matricule = matricule.strip()
        email = email.strip()

        for client in self.model.db.clients:
            if client["matricule"] == matricule:
                return False, "DUPLICATE_MATRICULE"

            if client["email"].lower() == email.lower():
                return False, "DUPLICATE_EMAIL"

        status_db = "staff" if status == "Personnel" else "student"

        self.model.db.clients.insert_row({"name": name, "first_name": first_name, "matricule": matricule, "email": email, "status": status_db, "banned": "0"})
        return True, ""

    # à revoir

    def get_emprunteurs_list(self) -> Table:
        return self.model.db.clients

    def get_equipements_list(self) -> Table:
        return self.model.db.items

    def get_emprunts_list(self) -> Table:
        return self.model.db.borrows

    def get_historique(self) -> Table:
        return self.model.db.logs

    def get_client_by_id(self, id):
        return self.model.db.clients.get_row_by_uuid(id)

    def get_last_borrow_info_of_item(self, item_id):
        def emprunt_date(emprunt):
            return emprunt["date"]
        emprunts = [
             emprunt
             for emprunt in self.get_emprunts_list()
             if emprunt["item_id"] == item_id
        ]
        emprunts = sorted(emprunts, key=emprunt_date, reverse=True)
        
        if len(emprunts) == 0:
            return None
        else:
            return emprunts[0]

if __name__ == "__main__":
    controller = Controller()