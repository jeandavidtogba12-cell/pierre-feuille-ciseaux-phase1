import tkinter as tk

# Création de la fenêtre
window = tk.Tk()
window.title("Pierre Feuille Ciseaux")
window.geometry("400x400")
window.resizable(False, False)

# Titre
lbl_titre = tk.Label(window, text="🎮 Pierre Feuille Ciseaux", font=("Arial", 16))
lbl_titre.pack(pady=10)

# Bouton jouer (pas encore fonctionnel)
btn_jouer = tk.Button(window, text="▶️ Jouer", width=15)
btn_jouer.pack(pady=5)

# Frame pour les boutons
frame_btn = tk.Frame(window)
frame_btn.pack(pady=10)

# Boutons de jeu (pas encore actifs)
btn_pierre = tk.Button(frame_btn, text="Pierre", width=10)
btn_feuille = tk.Button(frame_btn, text="Feuille", width=10)
btn_ciseaux = tk.Button(frame_btn, text="Ciseaux", width=10)

btn_pierre.grid(row=0, column=0, padx=5)
btn_feuille.grid(row=0, column=1, padx=5)
btn_ciseaux.grid(row=0, column=2, padx=5)

# Zone de résultat (vide)
lbl_resultat = tk.Label(window, text="Clique sur 'Jouer' pour commencer", font=("Arial", 12))
lbl_resultat.pack(pady=20)

# Boutons bas (pas encore actifs)
frame_bottom = tk.Frame(window)
frame_bottom.pack(pady=10)

btn_reset = tk.Button(frame_bottom, text="🔁 Réinitialiser")
btn_quitter = tk.Button(frame_bottom, text="❌ Quitter")

btn_reset.grid(row=0, column=0, padx=10)
btn_quitter.grid(row=0, column=1, padx=10)

# Lancer la fenêtre
window.mainloop()