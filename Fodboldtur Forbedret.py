import tkinter as tk
from tkinter import messagebox
import pickle
import os

# Filnavn til lagring
filename = 'betalinger.pk'
fodboldtur = {}

# Indlæs eksisterende data hvis filen findes
if os.path.exists(filename):
    with open(filename, 'rb') as infile:
        try:
            fodboldtur = pickle.load(infile)
        except Exception as e:
            print("Kunne ikke indlæse data:", e)
else:
    print("Ingen tidligere data fundet. Starter med tom liste.")

# Funktioner
def tilfoej_betaling():
    navn = navn_entry.get().strip()
    beloeb = beloeb_entry.get().strip()

    if not navn or not beloeb:
        messagebox.showerror("Fejl", "Både navn og beløb skal udfyldes.")
        return
    try:
        beloeb = float(beloeb)
        fodboldtur[navn] = beloeb
        opdater_liste()
        navn_entry.delete(0, tk.END)
        beloeb_entry.delete(0, tk.END)
    except ValueError:
        messagebox.showerror("Fejl", "Beløbet skal være et tal.")


def opdater_liste():
    listeboks.delete(0, tk.END)
    for navn, beloeb in fodboldtur.items():
        listeboks.insert(tk.END, f"{navn} : {beloeb} kr")


def gem_og_afslut():
    with open(filename, 'wb') as outfile:
        pickle.dump(fodboldtur, outfile)
    root.destroy()


def ryd_felter():
    navn_entry.delete(0, tk.END)
    beloeb_entry.delete(0, tk.END)


def luk_uden_gem():
    if messagebox.askyesno("Afslut", "Er du sikker på at du vil afslutte uden at gemme?"):
        root.destroy()

# GUI Setup
root = tk.Tk()
root.title("Fodboldtur App")

# Layout
navn_label = tk.Label(root, text="Navn:")
navn_label.grid(row=0, column=0, padx=5, pady=5, sticky='e')
navn_entry = tk.Entry(root)
navn_entry.grid(row=0, column=1, padx=5, pady=5)

beloeb_label = tk.Label(root, text="Beløb (kr):")
beloeb_label.grid(row=1, column=0, padx=5, pady=5, sticky='e')
beloeb_entry = tk.Entry(root)
beloeb_entry.grid(row=1, column=1, padx=5, pady=5)

add_button = tk.Button(root, text="Tilføj betaling", command=tilfoej_betaling)
add_button.grid(row=2, column=0, columnspan=2, pady=5)

listeboks = tk.Listbox(root, width=40)
listeboks.grid(row=3, column=0, columnspan=2, padx=5, pady=5)
opdater_liste()

gem_knap = tk.Button(root, text="Gem og afslut", command=gem_og_afslut)
gem_knap.grid(row=4, column=0, pady=10)

ryd_knap = tk.Button(root, text="Ryd felter", command=ryd_felter)
ryd_knap.grid(row=4, column=1, pady=10)

luk_knap = tk.Button(root, text="Luk uden at gemme", command=luk_uden_gem)
luk_knap.grid(row=5, column=0, columnspan=2, pady=5)

root.mainloop()