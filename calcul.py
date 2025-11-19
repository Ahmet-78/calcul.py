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

#  Fonction de calcul de la moyenne pondérée ===
def calcul_moyenne(coeff):
    total_points = 0
    total_coeffs = 0
    notes = {}

    for matiere, coeff in coeff.items():
        while True:
            try:
                note = float(input(f"Note pour {matiere} (coefficient {coeff}) : "))
                if 0 <= note <= 20:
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

# affichage du graphique des notes (c'est un test) 
import matplotlib.pyplot as plt

def afficher_notes(notes):
    matieres = list(notes.keys())
    valeurs = list(notes.values())

    plt.figure(figsize=(12, 6))
    plt.bar(matieres, valeurs, color='orange')
    plt.title("Notes par matière")
    plt.xlabel("Matières")
    plt.ylabel("Notes")
    plt.ylim(0, 20)
    plt.xticks(rotation=45)
    plt.grid(axis='y', linestyle='--', alpha=0.6)
    plt.tight_layout()
    plt.show()

if __name__ == "__main__":
    notes_utilisateur = calcul_moyenne(coef_ue1)
    afficher_notes(notes_utilisateur)
