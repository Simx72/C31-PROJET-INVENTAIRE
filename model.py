from pathlib import Path
from uuid import UUID, uuid4
from uuid import UUID
from typing import Generator, Any
import csv
import sys

# config var
APP_NAME = "projet-inventaire"

# DB


class Table:
    path: Path
    fields: set[str]
    rows: dict[UUID, dict[str, str]]

    def __init__(self, datadir: Path, filename: str, fields: set[str]):
        self.path = datadir / filename
        if "uuid" in fields:
            raise ValueError("Table fields must not contain \"uuid\". It is automatically added")
        self.fields = {"uuid"} | fields
        self.rows = dict()
        if self.path.exists():
            self.read_from_file()
        else:
            self.write_to_file()

    def exists(self, uuid: str) -> bool:
        self.read_from_file()
        uuid_parsed = UUID(uuid)
        for key in self.rows.keys():
            if key == uuid_parsed:
                return True
        return False

    def insert_row(self, values: dict[str, str]) -> str:
        # errors
        user_fields = self.fields.difference({"uuid"});
        invalid = set(values.keys()).difference(user_fields)
        if len(invalid) > 0:
            raise ValueError(f"Invalid fields provided: {tuple(invalid)}")
        missing = user_fields.difference(values.keys())
        if len(missing) > 0:
            raise ValueError(f"Missing fields: {tuple(missing)}")
        # save new record
        uuid = uuid4()
        self.rows[uuid] = values | { "uuid": str(uuid) }
        self.write_to_file()
        return str(uuid)

    def modify_row(self, uuid: str, values: dict[str, str]) -> bool:
        # errors
        user_fields = self.fields.difference({"uuid"})
        invalid = set(values.keys()).difference(user_fields)
        if len(invalid) > 0:
            raise ValueError(f"Invalid fields provided: {tuple(invalid)}")
        # get record
        record = self.rows[UUID(uuid)]
        for key, value in values.items():
            record[key] = value
        self.write_to_file()
        return True

    def delete_row(self, uuid):
        uuid = UUID(str(uuid))
        if uuid in self.rows:
            del self.rows[uuid]
            self.write_to_file()
            return True
        return False

    def get_row_by_uuid(self, uuid: str) -> dict[str, str]:
        self.read_from_file()
        return self.rows[UUID(uuid)]

    def get_all_rows(self) -> list[dict[str, str]]:
        self.read_from_file()
        # pyrefly: ignore[bad-return]
        return self.rows.values()

    def __iter__(self) -> Generator[dict[str, str], Any, Any]:
        for row in self.get_all_rows():
            yield row

    def __len__(self) -> int:
        return len(self.rows)

    def get_rows_by(self, field: str, value: str) -> list[dict[str, str]]:
        return [row for row in self.get_all_rows() if row[field] == value]

    def get_row_by(self, field: str, value: str) -> dict[str, str] | None:
        matches = self.get_rows_by(field, value)
        if len(matches) > 0:
            first_match = matches[0]
            return first_match
        else:
            return None

    def write_to_file(self):
        with open(self.path, "w", newline="", encoding="utf-8") as file:
            print("Writing database table ", self.path)
            writer = csv.DictWriter(file, self.fields)
            writer.writeheader()
            writer.writerows(self.rows.values())

    def read_from_file(self):
        with open(self.path, "r", encoding="utf-8-sig") as file:
            print("Reading database table ", self.path)
            data = csv.DictReader(file)
            self.rows.clear()
            for row in data:
                uuid = UUID(row["uuid"])
                self.rows[uuid] = { key:value for key, value in row.items() }

    def keys(self) -> tuple[UUID]:
        # pyrefly: ignore[bad-return]
        return self.rows.keys()

    def __getitem__(self, key: UUID) -> dict[str, str]:
        return self.rows[key]

class Db:
    users: Table
    logs: Table
    items: Table
    clients: Table

    def __init__(self):
        # get data dir
        datadir = Db._create_and_get_datadir()
        # create tables
        self.users   = Table(datadir, "users.csv",   {
            "username",
            "password"
        })
        self.logs    = Table(datadir, "logs.csv",    {
            "type",
            "user",
            "client",
            "details"
        })
        self.borrows = Table(datadir, "borrows.csv", {
            "date",
            "client_id",
            "item_id",
            "seconds" # number of seconds the item was borrowed (if a month, set to 3600*24*30)
        })
        self.items   = Table(datadir, "items.csv",   {
            "id",
            "name",
            "category",
            "conditions",
            "available", # "1" or "0"
            "borrower"
        })
        self.clients = Table(datadir, "clients.csv", {
            "name",
            "first_name",
            "matricule",
            "email",
            "status", # "staff" or "student"
            "banned"  # "1" or "0"
        })

        clients_modifies = False
        for client in self.clients.get_all_rows():
            valeurs_par_defaut = {
                "first_name": "",
                "matricule": "",
                "email": "",
                "banned": "0"
            }
            for champ, valeur in valeurs_par_defaut.items():
                if champ not in client or client[champ] is None:
                    client[champ] = valeur 
                    clients_modifies = True

        if clients_modifies:
            self.clients.write_to_file()

    @staticmethod
    def _get_datadir() -> Path:
        """
        Code de Stack Overflow

        Returns a parent directory path
        where persistent application data can be stored.

        # linux: ~/.local/share
        # macOS: ~/Library/Application Support
        # windows: C:/Users/<USER>/AppData/Roaming
        """

        home = Path.home()
        if sys.platform == "win32":
            return home / "AppData/Roaming"
        elif sys.platform == "linux":
            return home / ".local/share"
        elif sys.platform == "darwin":
            return home / "Library/Application Support"

    @staticmethod
    def _create_and_get_datadir() -> Path:
        my_datadir = Db._get_datadir() / APP_NAME
        my_datadir.mkdir(parents=True, exist_ok=True)
        return my_datadir

# ------------ MODEL -------------

class Model():
    db: Db
    def __init__(self):
        self.db = Db()
        # needs to delete ALL .csv files for it to work BEFORE EVERY MODIFICATION HERE, otherwise the code won't execute
        # Add admin user if no users
        if len(self.db.users) == 0:
            self.db.users.insert_row({ "username": "admin", "password": "0000" })
        # Add some borrowers/clients if no clients
        # if len(self.db.clients) == 0:
        #    self.db.clients.insert_row({ "name": "Employé", "first_name": "Test", "matricule": "TEST001", "email": "employe@test.com", "status": "staff", "banned": "0" })
        #    self.db.clients.insert_row({ "name": "Étudiant", "first_name": "Test", "matricule": "TEST002", "email": "etudiant@test.com", "status": "student", "banned": "0"  })
        # Add some equipements/items if no equipements
        if len(self.db.items) == 0:
            self.db.items.insert_row({ "id": "EQ_001", "name": "ordinateur_Acer", "category": "computer", "conditions": "good", "available": "1", "borrower": "" })
            self.db.items.insert_row({ "id": "EQ_002", "name": "ordinateur_Dell", "category": "computer", "conditions": "good", "available": "1", "borrower": "" })
            self.db.items.insert_row({ "id": "EQ_003", "name": "ordinateur_HP", "category": "computer", "conditions": "good", "available": "1", "borrower": "" })
            self.db.items.insert_row({ "id": "EQ_004", "name": "ordinateur_Lenovo", "category": "computer", "conditions": "good", "available": "1", "borrower": "" })
            self.db.items.insert_row({ "id": "EQ_005", "name": "ordinateur_Apple", "category": "computer", "conditions": "good", "available": "1", "borrower": "" })
            self.db.items.insert_row({ "id": "EQ_006", "name": "camera_Canon", "category": "camera", "conditions": "good", "available": "1", "borrower": "" })
            self.db.items.insert_row({ "id": "EQ_007", "name": "camera_Sony", "category": "camera", "conditions": "good", "available": "1", "borrower": "" })
            self.db.items.insert_row({ "id": "EQ_008", "name": "camera_Nikon", "category": "camera", "conditions": "good", "available": "1", "borrower": "" })
            self.db.items.insert_row({ "id": "EQ_009", "name": "camera_GoPro", "category": "camera", "conditions": "good", "available": "1", "borrower": "" })
            self.db.items.insert_row({ "id": "EQ_010", "name": "micro_Shure", "category": "microphone", "conditions": "good", "available": "1", "borrower": "" })
            self.db.items.insert_row({ "id": "EQ_011", "name": "micro_Rode", "category": "microphone", "conditions": "good", "available": "1", "borrower": "" })
            self.db.items.insert_row({ "id": "EQ_012", "name": "micro_Senheiser", "category": "microphone", "conditions": "good", "available": "1", "borrower": "" })
            self.db.items.insert_row({ "id": "EQ_013", "name": "projecteur_Epson", "category": "projector", "conditions": "good", "available": "1", "borrower": "" })
            self.db.items.insert_row({ "id": "EQ_014", "name": "projecteur_BenQ", "category": "projector", "conditions": "good", "available": "1", "borrower": "" })
            self.db.items.insert_row({ "id": "EQ_015", "name": "projecteur_Optoma", "category": "projector", "conditions": "good", "available": "1", "borrower": "" })
            self.db.items.insert_row({ "id": "EQ_016", "name": "ecran_LG", "category": "screen", "conditions": "good", "available": "1", "borrower": "" })
            self.db.items.insert_row({ "id": "EQ_017", "name": "ecran_Samsung", "category": "screen", "conditions": "good", "available": "1", "borrower": "" })
            self.db.items.insert_row({ "id": "EQ_018", "name": "ecran_Asus", "category": "screen", "conditions": "good", "available": "1", "borrower": "" })
            self.db.items.insert_row({ "id": "EQ_019", "name": "casques_Bose", "category": "headphones", "conditions": "good", "available": "1", "borrower": "" })
            self.db.items.insert_row({ "id": "EQ_020", "name": "casques_JBL", "category": "headphones", "conditions": "good", "available": "1", "borrower": "" })

    def validate_credentials(self, username: str, password: str) -> bool:
        for user in self.db.users:
            if user["username"] == username and user["password"] == password:
                return True
        return False