import tkinter as tk
from astronauci import Astronauci_Okno
from misje import Misje_Okno
from rakieta import Rakiety_Okno

root_main = tk.Tk()
root_main.title("BazaNASA 1.0.0")
root_main.geometry("500x560")
root_main.resizable(False, False)

image = tk.PhotoImage(file="NASA-Logo-Large.png")

tk.Button(root_main, text="Panel Astronautów", command=Astronauci_Okno,width=15).grid(row=1, column=2, pady=5)
tk.Button(root_main, text="Panel Misji", command=Misje_Okno,width=15).grid(row=2, column=2, pady=5)
tk.Button(root_main, text="Panel Rakiet", command=Rakiety_Okno,width=15).grid(row=3, column=2, pady=5)
tk.Label(root_main, image=image).grid(row=0,column=2,pady=5)

root_main.mainloop()