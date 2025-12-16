# ==============================
#   SKINCARE DIAGNOSTIC - GUI
#   Interface graphique Thonny
# ==============================

import tkinter as tk
from tkinter import ttk
from sklearn import tree
import numpy as np
import matplotlib.pyplot as plt

# ------------------------------
#   APPRENTISSAGE DU MODELE
# ------------------------------

X = [
    [1, 0, 0, 1],
    [1, 0, 0, 0],
    [0, 1, 0, 0],
    [0, 1, 1, 0],
    [0, 0, 1, 1],
    [0, 0, 0, 1],
    [1, 1, 0, 0],
    [1, 1, 1, 0],
]

Y = [
    "Peau sèche sensible",
    "Peau sèche",
    "Peau grasse",
    "Peau acnéique",
    "Peau acnéique sensible",
    "Peau sensible",
    "Peau mixte",
    "Peau mixte acnéique"
]

clf = tree.DecisionTreeClassifier()
clf = clf.fit(X, Y)

# ------------------------------
#  FONCTION DE DIAGNOSTIC
# ------------------------------
def diagnostiquer():
    seche = var_seche.get()
    grasse = var_grasse.get()
    acnee = var_acnee.get()
    sensible = var_sensible.get()

    data = np.array([[seche, grasse, acnee, sensible]])
    prediction = clf.predict(data)

    lbl_result.config(text="✨ Diagnostic : " + prediction[0])

    # Animation effet "fade-in"
    fade_in(lbl_result)


# Animation fade-in text
def fade_in(widget, step=0):
    if step <= 1:
        widget.configure(foreground=f"#000000{int(step*255):02x}")
        widget.after(30, lambda: fade_in(widget, step+0.05))


# ------------------------------
#           GUI
# ------------------------------
root = tk.Tk()
root.title("SkinCare AI Diagnostic")
root.geometry("500x560")
root.configure(bg="#fdecec")   # rose pastel doux

# --------- Style moderne ----------
style = ttk.Style()
style.configure("TCheckbutton",
                font=("Arial", 13),
                background="#fdecec")

style.configure("TButton",
                font=("Arial", 14, "bold"),
                padding=10)

# ----------- Titres ---------------
lbl_title = tk.Label(root,
                     text="💗 SkinCare Diagnostic Assistant 💗",
                     bg="#fdecec",
                     font=("Arial", 20, "bold"))
lbl_title.pack(pady=20)

lbl_sub = tk.Label(root,
                   text="Sélectionne les caractéristiques de ta peau :",
                   bg="#fdecec",
                   font=("Arial", 14))
lbl_sub.pack(pady=10)

# ----------- Variables ------------
var_seche = tk.IntVar()
var_grasse = tk.IntVar()
var_acnee = tk.IntVar()
var_sensible = tk.IntVar()

# ---------- Cadre -----------
frame = tk.Frame(root, bg="white", bd=2, relief="groove")
frame.pack(pady=15, padx=20)

ttk.Checkbutton(frame, text="Peau sèche", variable=var_seche).pack(anchor="w", pady=5, padx=10)
ttk.Checkbutton(frame, text="Peau grasse", variable=var_grasse).pack(anchor="w", pady=5, padx=10)
ttk.Checkbutton(frame, text="Acné", variable=var_acnee).pack(anchor="w", pady=5, padx=10)
ttk.Checkbutton(frame, text="Peau sensible", variable=var_sensible).pack(anchor="w", pady=5, padx=10)

# ---------- Bouton diagnostiquer ----------
btn = tk.Button(root,
                text="✨ Diagnostiquer ✨",
                font=("Arial", 16, "bold"),
                bg="#ffb6c1",
                fg="white",
                activebackground="#ff9aae",
                relief="flat",
                command=diagnostiquer)

btn.pack(pady=25)

# Effet hover
def on_enter(e): btn.config(bg="#ff9aae")
def on_leave(e): btn.config(bg="#ffb6c1")

btn.bind("<Enter>", on_enter)
btn.bind("<Leave>", on_leave)

# ---------- Zone de résultat ----------
lbl_result = tk.Label(root,
                      text="",
                      bg="#fdecec",
                      font=("Arial", 18, "bold"))
lbl_result.pack(pady=20)


# ---------- Bouton afficher arbre ----------
def afficher_arbre():
    plt.figure(figsize=(14, 10))
    tree.plot_tree(clf,
                   feature_names=["Peau sèche", "Peau grasse", "Acné", "Sensibilité"],
                   class_names=Y,
                   filled=True,
                   rounded=True)
    plt.show()

btn_tree = tk.Button(root,
                     text="📊 Afficher l'arbre de décision",
                     font=("Arial", 12),
                     bg="#ffd1d9",
                     relief="flat",
                     command=afficher_arbre)
btn_tree.pack(pady=10)

# ------------------------------
root.mainloop()

