import tkinter as tk
from tkinter import messagebox

alfabet = "abcdefghijklmnopqrstuvwxyzæøåABCDEFGHIJKLMNOPQRSTUVWXYZÆØÅ-_?!:=.,;'<>()[]{}+^~/&#*1234567890 "

kryptAlfabet = {bogstav: alfabet.index(bogstav) + 1 for bogstav in alfabet}

def findindex(text):
    templist = []
    for char in text:
        for x in kryptAlfabet:
            if char == x:
                templist.append(kryptAlfabet[x])
    return templist

def krypter(tekst,nøgle):
    loops = 0
    templist = []
    while loops < len(tekst):
        kryptIndex = tekst[loops] + nøgle[loops%len(nøgle)]
        if kryptIndex > len(alfabet):
            kryptIndex -= len(alfabet)
        templist.append(kryptIndex)
        loops += 1
    return templist

def dekrypter(tekst,nøgle):
    loops = 0
    list = []
    while loops < len(tekst):
        kryptIndex = tekst[loops] - nøgle[loops%len(nøgle)]
        if kryptIndex < 0:
            kryptIndex += len(alfabet)
        elif kryptIndex == 0:
            kryptIndex = len(alfabet)
        list.append(kryptIndex)
        loops += 1
    return list

def rekonstruer(indexes):
    text = ""
    for x in indexes:
        for key, value in kryptAlfabet.items():
            if value == x:
                text += key
            elif x == 0 and value != x:
                text += "!"
    return text

def aktiverKryptering(besked, nøgle):
    inputIndexes = findindex(besked)
    nøgleIndexes = findindex(nøgle)
    kryptIndexes = krypter(inputIndexes, nøgleIndexes)
    rekonstruktion = rekonstruer(kryptIndexes)

    root.clipboard_clear()
    root.clipboard_append(rekonstruktion)
    root.update()

    messagebox.showinfo("Resultat", f"Din krypterede besked er:\n{rekonstruktion}\n\n(Kopieret til udklipsholder)")


def aktiverDekryptering(besked, nøgle):
    inputIndexes = findindex(besked)
    nøgleIndexes = findindex(nøgle)
    kryptIndexes = dekrypter(inputIndexes, nøgleIndexes)
    rekonstruktion = rekonstruer(kryptIndexes)

    root.clipboard_clear()
    root.clipboard_append(rekonstruktion)
    root.update()

    messagebox.showinfo("Resultat", f"Din dekrypterede besked er:\n{rekonstruktion}\n\n(Kopieret til udklipsholder)")

mainColor = "#E4ECF7"

root = tk.Tk()
root.title("Vigenère Kryptering & Dekryptering")
root.geometry("850x700")
root.configure(bg=mainColor)

programLabel = tk.Label(root, text="VIGENÉRE KRYPTERING", font=("Arial", 32), fg="#263566", bg=mainColor)
programLabel.pack(pady=50)

tk.Label(root, text="Tekst:", font=("Arial", 28), bg=mainColor, fg="#263566").pack()
entry_text = tk.Entry(root, width=40, font=("Arial", 24), bg="#DCE9F7")
entry_text.pack(pady=40)

tk.Label(root, text="Nøgle:", font=("Arial", 28), bg=mainColor, fg="#263566").pack()
entry_key = tk.Entry(root, width=40, font=("Arial", 24), bg="#DCE9F7")
entry_key.pack(pady=40)

button_frame = tk.Frame(root, bg=mainColor)
button_frame.pack(pady=60)

kryptButton = tk.Button(
    button_frame,
    text="Kryptering",
    font=("Arial", 24),
    width=16, height=1,
    bg="#75C98B",
    command=lambda: aktiverKryptering(entry_text.get(), entry_key.get()))
kryptButton.pack(side="left", padx=30)

dekryptButton = tk.Button(
    button_frame,
    text="Dekryptering",
    font=("Arial", 24),
    width=16,
    height=1,
    bg="#C97584",
    command=lambda: aktiverDekryptering(entry_text.get(), entry_key.get()))
dekryptButton.pack(side="left", padx=30)

root.mainloop()