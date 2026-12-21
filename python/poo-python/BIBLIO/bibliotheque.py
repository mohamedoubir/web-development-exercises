class livre:
    def __init__(self,titre,auteur,anne_publication):
        self.__titre=titre
        self.__auteur=auteur
        self.__anne_publication=anne_publication

    def get_titre(self):
        return self.__titre
    
    def get_anne_publication(self):
        return self.__anne_publication
    
    def set_anne_publication(self,new_anne_publication):
        self.__anne_publication=new_anne_publication

    def afficher_details(self):
        return f"| titre : {self.__titre} | auteur : {self.__auteur} | anne de publication : {self.get_anne_publication()}"
    
    def __del__(self):
        return f"le livre est supprimer"
    
class bibliotheque:
    def __init__(self):
        self.__livre=[]
        

    def  ajouter_livre(self,livre):
        self.__livre.append(livre)
        return f"le livre {livre} est ajouter "
    

    def supprimer_livre(self,titre):
        for i in self.__livre:
            if i.get_titre()==titre:
                self.__livre.remove(i)
                return f" le livre {i.get_titre()} est supprimer "
        else:
            return f"le nom de livre pas existe "
    

    def afficher_bibliotheque(self):
    
        for i in range(len(self.__livre)):
            print(f"livre {i+1} {self.__livre[i].afficher_details()}")
            print("________________________________________________________________________________")
            

livre1  = livre("1984", "George Orwell", 1949)
livre2  = livre("Le Petit Prince", "Antoine de Saint-Exupéry", 1943)
livre3  = livre("L'Étranger", "Albert Camus", 1942)
livre4  = livre("Les Misérables", "Victor Hugo", 1862)


bibliotheque1=bibliotheque()
bibliotheque1.ajouter_livre(livre1)
bibliotheque1.ajouter_livre(livre2)
bibliotheque1.ajouter_livre(livre3)
bibliotheque1.ajouter_livre(livre4)
bibliotheque1.afficher_bibliotheque()

print()
print(bibliotheque1.supprimer_livre("1984"))
print()

bibliotheque1.afficher_bibliotheque()

