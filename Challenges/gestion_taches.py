def ajouter_tache(taches, nom, priorite):
    if priorite not in ['haute', 'moyenne', 'basse']:
        priorite = 'moyenne'
    taches.append({'nom': nom, 'priorite': priorite})
    return priorite

def supprimer_tache(taches, index):
    if 0 <= index < len(taches):
        return taches.pop(index)
    return None

def filtrer_taches(taches, priorite=None):
    if not priorite or priorite == 'toutes':
        return taches
    return [t for t in taches if t['priorite'] == priorite]

def main():
    taches = []
    
    while True:
        print("\n--- Gestionnaire de Tâches ---")
        print("1. Ajouter une tâche")
        print("2. Supprimer une tâche")
        print("3. Afficher les tâches")
        print("4. Quitter")
        
        choix = input("Choisissez une option (1-4): ")
        
        if choix == '1':
            nom = input("Nom de la tâche: ")
            print("Priorité (haute, moyenne, basse):")
            prio = input("Votre choix: ").lower()
            
            final_prio = ajouter_tache(taches, nom, prio)
            print(f"Tâche '{nom}' ajoutée (Priorité: {final_prio}).")
            
        elif choix == '2':
            if not taches:
                print("Aucune tâche à supprimer.")
                continue
                
            print("\nListe des tâches à supprimer:")
            for i, tache in enumerate(taches):
                print(f"{i + 1}. {tache['nom']} ({tache['priorite']})")
                
            try:
                num = int(input("Entrez le numéro de la tâche à supprimer: "))
                removed = supprimer_tache(taches, num - 1)
                if removed:
                    print(f"Tâche '{removed['nom']}' supprimée.")
                else:
                    print("Numéro invalide.")
            except ValueError:
                print("Entrée invalide.")
                
        elif choix == '3':
            if not taches:
                print("La liste de tâches est vide.")
                continue
                
            filtre = input("Filtrer par priorité (haute, moyenne, basse) ou 'toutes' pour tout afficher: ").lower()
            
            resultats = filtrer_taches(taches, filtre)
            
            print("\n--- Liste des Tâches ---")
            if resultats:
                for tache in resultats:
                    print(f"- {tache['nom']} [Priorité: {tache['priorite']}]")
            else:
                print(f"Aucune tâche trouvée pour la priorité '{filtre}'.")
                
        elif choix == '4':
            print("Au revoir !")
            break
        else:
            print("Option invalide, veuillez réessayer.")

if __name__ == "__main__":
    main()
