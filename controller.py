from model.database import Table
from model.model import Model
from view.view import View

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
            self.view.show_frame("MenuPrincipal")
        # return
        return is_valid 

    def get_emprunteurs_list(self) -> Table:
        return  self.model.db.clients

    def get_equipements_list(self) -> Table:
        return  self.model.db.items

    def get_emprunts_list(self) -> Table:
        return  self.model.db.borrows

    def get_historique(self) -> Table:
        return  self.model.db.logs

if __name__ == "__main__":
    print("Error: Don't run this file directly!\nInstead, run:    python main.py")