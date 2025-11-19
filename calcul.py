coef_ue1 = {
    'R101': 10,
    'R102': 10,
    'R103': 7,
    'R104': 7,
    'R106': 5,
    'R108': 6,
    'R110': 5,
    'R111': 4,
    'R112': 2,
    'R113': 5,
    'R114': 5,
    'SAE11': 20,
    'SAE12': 20,
    'SAE16': 7,
}
#coef_ue2 = {
    'R101': 4,
    'R103': 2,
    'R104': 8,
    'R105': 6,
    'R110': 5,
    'R111': 5,
    'R112': 2,
    'R113': 9,
    'R114': 9,
    'R115': 3,
    'SAE13': 29,
    'SAE16': 7,
}
#coef_ue3 = {
    'R101': 4,
    'R103': 2,
    'R106': 5,
    'R107': 15,
    'R108': 6,
    'R109': 4,
    'R110': 5,
    'R111': 5,
    'R112': 2,
    'R115': 3,
    'SAE14': 20,
    'SAE15': 20,
    'SAE16': 7,
}
# fonction de calcul de moyenne 
def calcul_moyenne(coefs):
    total_points = 0
    total_coeffs = 0
    notes = {}

    for matiere, coef in coefs.items():
        while True:
            try:
                note = float(input(f"Note pour {matiere} (coefficient {coef}) : "))
                if 0 <= note <= 20:
                    break
                else:
                    print(" La note doit être entre 0 et 20.")
            except ValueError:
                print(" Entrée invalide. Veuillez entrer un nombre.")
    
        notes[matiere] = note
        total_points += note * coef
        total_coeffs += coef

    moyenne = total_points / total_coeffs if total_coeffs != 0 else 0
    print(f"\n Moyenne pondérée : {moyenne:.2f}/20")
    return notes

# === Fonction pour afficher un graphique des notes ===
import matplotlib.pyplot as plt

def get_color(notes):
    if notes > 10:
        return 'green'
    elif 8 < notes <= 10:
        return 'orange'
    else:
        return 'red'
        
def afficher_notes(notes):
    matieres = list(notes.keys())
    valeurs = list(notes.values())
    couleurs = [get_color(note) for note in valeurs]
    plt.figure(figsize=(12, 6))
    plt.bar(matieres, valeurs, color=couleurs)
    plt.title("Notes par matière")
    plt.xlabel("Matières")
    plt.ylabel("Notes")
    plt.ylim(0, 20)
    plt.xticks(rotation=45)
    plt.grid(axis='y', linestyle='--', alpha=0.6)
    plt.tight_layout()
    plt.show()

# === Programme principal =
if __name__ == "__main__":
    notes_utilisateur = calcul_moyenne(coef_ue1)
    afficher_notes(notes_utilisateur)
