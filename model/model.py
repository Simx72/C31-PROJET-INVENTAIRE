
# from model.usager import Usager
# # from database import Db
# from model.database import Db
# import controller as controller
#
#
# class Model():
#     db: Db
#     def __init__(self):
#         self.db = Db()
#         self.usager = Usager(self, controller.controller.usager)

#from database import Db
from model.database import Db
from model.usager import Usager
# import controller as c
import controller as c

from model.usager import Usager
from model.database import Db
from model.usager import Usager


class Model():
    db: Db
    DataPersonnel: DataPersonnel
    def __init__(self):
        self.db = Db()

        self.usager = Usager(self, self.usager)

        # Add admin user if no users
        if len(self.db.users) == 0:
            self.db.users.insert_row({ "username": "admin", "password": "0000" })
        # Add some borrowers/clients if no clients
        if len(self.db.clients) == 0:
            self.db.clients.insert_row({ "name": "Test Employé", "status": "staff" })
            self.db.clients.insert_row({ "name": "Test Étudiant", "status": "student" })
        # Add some equipements/items if no equipements
        if len(self.db.clients) == 0:
            self.db.items.insert_row({ "id": "EQ_001", "name": "ordinateur_Acer", "category": "computer", "conditions": "good", "borrow_status": "ready", "borrower": "" })
            self.db.items.insert_row({ "id": "EQ_002", "name": "ordinateur_Dell", "category": "computer", "conditions": "good", "borrow_status": "ready", "borrower": "" })
            self.db.items.insert_row({ "id": "EQ_003", "name": "ordinateur_HP", "category": "computer", "conditions": "good", "borrow_status": "ready", "borrower": "" })
            self.db.items.insert_row({ "id": "EQ_004", "name": "ordinateur_Lenovo", "category": "computer", "conditions": "good", "borrow_status": "ready", "borrower": "" })
            self.db.items.insert_row({ "id": "EQ_005", "name": "ordinateur_Apple", "category": "computer", "conditions": "good", "borrow_status": "ready", "borrower": "" })
            self.db.items.insert_row({ "id": "EQ_006", "name": "camera_Canon", "category": "camera", "conditions": "good", "borrow_status": "ready", "borrower": "" })
            self.db.items.insert_row({ "id": "EQ_007", "name": "camera_Sony", "category": "camera", "conditions": "good", "borrow_status": "ready", "borrower": "" })
            self.db.items.insert_row({ "id": "EQ_008", "name": "camera_Nikon", "category": "camera", "conditions": "good", "borrow_status": "ready", "borrower": "" })
            self.db.items.insert_row({ "id": "EQ_009", "name": "camera_GoPro", "category": "camera", "conditions": "good", "borrow_status": "ready", "borrower": "" })
            self.db.items.insert_row({ "id": "EQ_010", "name": "micro_Shure", "category": "microphone", "conditions": "good", "borrow_status": "ready", "borrower": "" })
            self.db.items.insert_row({ "id": "EQ_011", "name": "micro_Rode", "category": "microphone", "conditions": "good", "borrow_status": "ready", "borrower": "" })
            self.db.items.insert_row({ "id": "EQ_012", "name": "micro_Senheiser", "category": "microphone", "conditions": "good", "borrow_status": "ready", "borrower": "" })
            self.db.items.insert_row({ "id": "EQ_013", "name": "projecteur_Epson", "category": "projector", "conditions": "good", "borrow_status": "ready", "borrower": "" })
            self.db.items.insert_row({ "id": "EQ_014", "name": "projecteur_BenQ", "category": "projector", "conditions": "good", "borrow_status": "ready", "borrower": "" })
            self.db.items.insert_row({ "id": "EQ_015", "name": "projecteur_Optoma", "category": "projector", "conditions": "good", "borrow_status": "ready", "borrower": "" })
            self.db.items.insert_row({ "id": "EQ_016", "name": "ecran_LG", "category": "screen", "conditions": "good", "borrow_status": "ready", "borrower": "" })
            self.db.items.insert_row({ "id": "EQ_017", "name": "ecran_Samsung", "category": "screen", "conditions": "good", "borrow_status": "ready", "borrower": "" })
            self.db.items.insert_row({ "id": "EQ_018", "name": "ecran_Asus", "category": "screen", "conditions": "good", "borrow_status": "ready", "borrower": "" })
            self.db.items.insert_row({ "id": "EQ_019", "name": "casques_Bose", "category": "headphones", "conditions": "good", "borrow_status": "ready", "borrower": "" })
            self.db.items.insert_row({ "id": "EQ_020", "name": "casques_JBL", "category": "headphones", "conditions": "good", "borrow_status": "ready", "borrower": "" })

    def validate_credentials(self, username: str, password: str) -> bool:
        for user in self.db.users:
            if user["username"] == username and user["password"] == password:
                return True
        return False

