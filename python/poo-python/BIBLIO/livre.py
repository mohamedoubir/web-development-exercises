class livre:
        
    def __init__(self, titre,auteur,nb_pages):
        self. titre= titre
        self.auteur=auteur
        self.nb_pages=nb_pages
    def __str__(self):
        return f"le titre [{self.titre}] \nl'auteur [{self.auteur}] \nle nombre de page [({self.nb_pages})]"
    def __len__(self):
        return int(self.nb_pages)
    
    def __eq__(self, other):
        if self.titre==other.titre and self.auteur==other.auteur:
            return True
        else:
            return False
    def __lt__(self, other):
        if self.nb_pages<other.nb_pages:
            return f"le livre '{self.titre}' [{self.nb_pages} pages] est inferieur a '{other.titre}' [{other.nb_pages} pages]"
        else:
            return f"le livre '{other.titre}' [{other.nb_pages} pages] est inferieur a '{self.titre}' [{self.nb_pages} pages]"
    def __add__(self, other):
        return f" la somme de page de deux livre est {int(self.nb_pages+other.nb_pages)}"

livre1=livre("antigone","ahmed",120)
livre2=livre("la boite","brahim",100)

print(livre1.__add__(livre2))