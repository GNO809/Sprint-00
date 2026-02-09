def calculer_moyenne_salaire(employes):
    if not employes:
        return 0
    
    total_salaire = 0
    for employe in employes:
        total_salaire += employe['salaire']
    
    return total_salaire / len(employes)

def afficher_employes_sup_moyenne(employes, moyenne):
    print(f"\nSalaire moyen: {moyenne:.0f} FCFA")
    print("-" * 30)
    print("Employés avec un salaire supérieur à la moyenne :")
    
    compteur = 0
    for employe in employes:
        if employe['salaire'] > moyenne:
            print(f"- {employe['nom']} ({employe['poste']}): {employe['salaire']} FCFA")
            compteur += 1
            
    if compteur == 0:
        print("Aucun employé n'a un salaire supérieur à la moyenne.")

def main():
    # Création d'une liste de dictionnaires pour stocker les employés
    employes = [
        {
            "nom": "Aminata Diop",
            "age": 28,
            "poste": "Développeuse",
            "salaire": 800000
        },
        {
            "nom": "Moussa Ndiaye",
            "age": 35,
            "poste": "Chef de projet",
            "salaire": 1200000
        },
        {
            "nom": "Cheikh Fall",
            "age": 24,
            "poste": "Stagiaire",
            "salaire": 150000
        },
        {
            "nom": "Fatou Sow",
            "age": 42,
            "poste": "Directrice Technique",
            "salaire": 2500000
        },
        {
            "nom": "Oumar Ba",
            "age": 31,
            "poste": "Designer",
            "salaire": 600000
        }
    ]
    
    print("--- Liste des Employés ---")
    for emp in employes:
        print(f"Nom: {emp['nom']}, Poste: {emp['poste']}, Salaire: {emp['salaire']} FCFA")
    
    # Calcul du salaire moyen
    moyenne = calculer_moyenne_salaire(employes)
    
    # Affichage des employés au-dessus de la moyenne
    afficher_employes_sup_moyenne(employes, moyenne)

if __name__ == "__main__":
    main()
