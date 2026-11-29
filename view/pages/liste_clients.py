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
    # self.label_date = tk.Label(parent, text="Date", font=("Arial", 16))
    # self.label_date.pack(side="top", padx=10, pady=(0, 1))
    #
    # self.label_nom = tk.Label(parent, text="Nom", font=("Arial", 16))
    # self.label_nom.pack(side="top", padx=13, pady=(0, 1))







# tests
if __name__ == "__main__":
  root = tk.Tk()
  root.geometry("600x400")
  page = Liste_client(root)

  tk.mainloop()