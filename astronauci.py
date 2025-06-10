import pymongo
import tkinter as tk
from tkinter import messagebox, ttk

def Astronauci_Okno():
    # MongoDB
    try:
        klient = pymongo.MongoClient("mongodb://localhost:27017/")
        db = klient["BazaNASA"]
        kolekcja = db["astronauci"]
    except Exception as e:
        print("Błąd połączenia z MongoDB:", e)
        exit()
    root = tk.Toplevel()
    root.title("BazaNASA 1.0.0")
    ttk.Style().theme_use('classic')
    # root.geometry("600x400")
    # root.resizable(False, False)

    # --- UI ---
    fields = {
        "Imie": tk.StringVar(),
        "Nazwisko": tk.StringVar(),
        "Wiek": tk.IntVar(),
        "Pochodzenie": tk.StringVar(),
        "Ranga": tk.StringVar(),
        "MisjaID": tk.IntVar()
    }

    selected_item_id = None
    limit_var = tk.IntVar(value=kolekcja.count_documents({}))
    row = 0
    for label, var in fields.items():
        tk.Label(root, text=label).grid(row=row, column=0, padx=10, pady=5, sticky="e")
        tk.Entry(root, textvariable=var, width=40).grid(row=row, column=1, padx=10, pady=5)
        row += 1

    # DODAJ
    def dodaj_misje():
        global selected_item_id
        dane = {k: v.get() if k in ("Wiek", "MisjaID", "rakietaID", "Numer") else v.get().strip() for k, v in fields.items()}
        try:
            dane["Wiek"] = int(dane["Wiek"])
            if selected_item_id:  # Modyfikacja istniejącej
                wartosci = tree.item(selected_item_id)["values"]
                zapytanie = {k: wartosci[i] for i, k in enumerate(fields.keys())}
                zapytanie["Wiek"] = int(zapytanie["Wiek"])
                kolekcja.update_one(zapytanie, {"$set": dane})
                messagebox.showinfo("Sukces", "Dane Astronauty zaktualizowane!")
                selected_item_id = None
            else:
                kolekcja.insert_one(dane)
                messagebox.showinfo("Sukces", "Astronauta dodany!")
            odswiez_liste()
            for v in fields.values():
                v.set("")
        except ValueError:
            messagebox.showerror("Błąd", "Wiek musi być liczbą całkowitą.")
        except Exception as e:
            messagebox.showerror("Błąd", f"Nie udało się dodać/zaktualizować astronauty: {e}")

    # QUERY
    def szukaj_astronautow():
        query = {}
        for k in fields.keys():
            value = query_vars[k].get().strip()
            mode = regex_options[k].get()

            if not value:
                continue

            if k in ("Wiek", "MisjaID", "rakietaID", "Numer"):
                try:
                    int_value = int(value)
                except ValueError:
                    messagebox.showerror("Błąd", "Wiek musi być liczbą całkowitą.")
                    return
                
                mode = regex_options[k].get()
                if mode == "== ...":
                    query[k] = int_value
                elif mode == "< ...":
                    query[k] = {"$gt": int_value}
                elif mode == "> ...":
                    query[k] = {"$lt": int_value}
                elif mode == "<= ...":
                    query[k] = {"$gte": int_value}
                elif mode == ">= ...":
                    query[k] = {"$lte": int_value}
                else:
                    query[k] = int_value
            else:
                if mode == "zawiera":
                    regex = value
                elif mode == "zaczyna się od":
                    regex = f"^{value}"
                elif mode == "kończy się na":
                    regex = f"{value}$"
                elif mode == "dokładnie":
                    regex = f"^{value}$"
                else:
                    regex = value

                query[k] = {"$regex": regex, "$options": "i"}  # case-insensitive

        tree.delete(*tree.get_children())
        try:
            limit = limit_var.get()
            for doc in kolekcja.find(query).limit(limit):
                tree.insert("", "end", values=[doc.get(k, "") for k in fields.keys()])
        except Exception as e:
            messagebox.showerror("Błąd", f"Nie można załadować danych: {e}")

    def resetuj_filtr():
        for v in query_vars.values():
            v.set("")
        odswiez_liste()

    # USUN
    def usun_misje():
        zaznaczone = tree.selection()
        if not zaznaczone:
            messagebox.showwarning("Brak wyboru", "Zaznacz astronautę do usunięcia.")
            return

        for item_id in zaznaczone:
            wartosci = tree.item(item_id)["values"]
            zapytanie = {k: wartosci[i] for i, k in enumerate(fields.keys())}
            try:
                if "Wiek" in zapytanie:
                    zapytanie["Wiek"] = int(zapytanie["Wiek"])
                kolekcja.delete_one(zapytanie)
                tree.delete(item_id)
            except Exception as e:
                messagebox.showerror("Błąd", f"Nie udało się usunąć: {e}")

    def zaladuj_do_edycji(event):
        global selected_item_id
        zaznaczone = tree.selection()
        if not zaznaczone:
            return
        selected_item_id = zaznaczone[0]
        wartosci = tree.item(selected_item_id)["values"]
        for i, k in enumerate(fields.keys()):
            fields[k].set(wartosci[i])

    # Przyciski
    tk.Button(root, text="Dodaj / zaaktualizuj Astronautę", command=dodaj_misje, bg="#4CAF50", fg="white").grid(row=row, column=1, pady=10)
    tk.Button(root, text="Usuń Astronautę", command=usun_misje, bg="#f44336", fg="white").grid(row=row, column=1, pady=5, sticky="w")

    row += 1
    tk.Label(root, text="--- FILTRY ZAPYTANIA ---").grid(row=row, column=0, columnspan=2, pady=(20, 5))
    row += 1
    tk.Button(root, text="Resetuj filtr", command=resetuj_filtr).grid(row=row, column=1, pady=5)
    tk.Button(root, text="Szukaj", command=szukaj_astronautow, bg="#2196F3", fg="white").grid(row=row, column=1, pady=5,padx=10, sticky="w")

    row += 1
    tk.Label(root, text="Limit wyników:").grid(row=row, column=0, padx=10, pady=5, sticky="e")
    tk.Spinbox(root, from_=0, to=1000, textvariable=limit_var, width=10).grid(row=row, column=1, sticky="w", padx=5, pady=5)

    row += 1

    regex_modes = ["zawiera", "zaczyna się od", "kończy się na", "dokładnie"]
    regex_int_modes = ["> ...","< ...","== ...",">= ...","<= ..."]
    query_vars = {k: tk.StringVar() for k in fields.keys()}
    regex_options = {k: tk.StringVar(value="zawiera") for k in fields.keys()}  # default to "contains"

    for k in fields.keys():
        tk.Label(root, text=f"{k}").grid(row=row, column=0, padx=10, pady=2, sticky="e")

        entry = tk.Entry(root, textvariable=query_vars[k], width=25)
        entry.grid(row=row, column=1, padx=5, pady=2, sticky="w")

        menu = ttk.Combobox(root, textvariable=regex_options[k], values=regex_int_modes if k in ("Wiek", "MisjaID", "rakietaID", "Numer") else regex_modes, width=15, state="readonly")
        menu.grid(row=row, column=1, padx=5, pady=2)

        row += 1

    # Treeview
    tree = ttk.Treeview(root, columns=list(fields.keys()), show="headings", height=8)

    for col in fields.keys():
        tree.heading(col, text=col)
        tree.column(col, width=80 if col == "Wiek" else 100)

    tree.grid(row=row+1, column=0, columnspan=2, padx=10, pady=10)
    tree.bind("<<TreeviewSelect>>", zaladuj_do_edycji)

    
    def odswiez_liste():
        for i in tree.get_children():
            tree.delete(i)
        try:
            limit = limit_var.get()
            for doc in kolekcja.find().limit(limit):
                tree.insert("", "end", values=[doc.get(k, "") for k in fields.keys()])
        except Exception as e:
            messagebox.showerror("Błąd", f"Nie można załadować danych: {e}")

   
    odswiez_liste()

   
    root.mainloop()
