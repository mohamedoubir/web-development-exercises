class Paiement:
    def __init__(self, paiements_initiaux: dict):
        self._paiements = paiements_initiaux 
        self.journal = []
        self._fichier = "simulation_fichier.txt" 

    def afficher_paiements(self):
        for membre, montant in self._paiements.items(): 
            print(f"{membre}: {montant} DH")

    def traiter_paiement(self, nom: str, montant):
        if not isinstance(montant, (int, float)): 
            raise KeyError("Le montant fourni n'est pas numérique.") 
        self._paiements[nom] = montant 
        self.journal.append(f"Paiement traité pour {nom} : {montant} DH")

    def sauvegarder_journal(self):
        print(f"--- Tentative de sauvegarde dans {self._fichier} ---") 
        try: 
            self.journal.append("Sauvegarde réussie des données.")
        except Exception as e:
            self.journal.append(f"Erreur lors de la sauvegarde : {e}") 
        finally: 
            self.journal.append("Opération terminée") 
            print("[Finally] Libération des ressources et fermeture du fichier simulé.")