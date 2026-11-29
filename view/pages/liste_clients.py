import tkinter as tk
class Liste_client(tk.Frame):
  def __init__(self, parent):
    tk.Frame.__init__(self, parent)

    #A TERMINER (a voir si besoin)


    #self.label = tk.Label(self, text="Bonjourr. C'est le Login")
    #self.label.pack()
    #self.pack()

    # INSCIRPTION

    # titre
    self.label_titre = tk.Label(parent, text="Historique", font=("Arial", 16, "bold"))
    self.label_titre.pack(pady=(0, 15))

    # titre des classes
    # la ligne x
    ligne_titles = tk.Frame(parent)
    ligne_titles.pack(fill="x", padx=100, pady=(10, 8))

    self.label_nom = tk.Label(ligne_titles, text="Date", font=("Arial", 16))
    self.label_nom.pack(side="left", padx=15, pady=(0, 20))

    self.label_nom = tk.Label(ligne_titles, text="Nom", font=("Arial", 16))
    self.label_nom.pack(side="left", padx=60, pady=(0, 20))

    self.label_equipement = tk.Label(ligne_titles, text="Equipement", font=("Arial", 16))
    self.label_equipement.pack(side="left", padx=20, pady=(0, 20))





# tests
if __name__ == "__main__":
  root = tk.Tk()
  root.geometry("600x400")
  page = Liste_client(root)

  tk.mainloop()