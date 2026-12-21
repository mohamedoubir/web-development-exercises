
from music.utilisateur import Utilisateur

class AbonneStandard(Utilisateur): # [cite: 10]
    def peut_sauter_publicites(self): return True # [cite: 11]
    def nombre_lectures_simultanees(self): return 2 # [cite: 11]

    def __str__(self): # [cite: 19]
        return f"Abonné Standard '{self._identifiant}' - {self._nom} - 2 écoutes simultanées autorisées"

class AbonnePremium(Utilisateur): # [cite: 12]
    def peut_ecouter_hors_ligne(self): return True # [cite: 13]
    def peut_sauter_publicites(self): return True # [cite: 13]
    def nombre_lectures_simultanees(self): return 5 # [cite: 13]

    def __str__(self): # [cite: 20]
        return f"Abonné Premium '{self._identifiant}' - {self._nom} - Accès complet illimité"

class AbonneFamilial(AbonnePremium): # [cite: 14]
    def __init__(self, identifiant, nom, email, date_inscription, membres_famille):
        super().__init__(identifiant, nom, email, date_inscription)
        self.membres_famille = membres_famille # [cite: 14]

    def nombre_lectures_simultanees(self): # [cite: 15]
        return len(self.membres_famille) * 2

    