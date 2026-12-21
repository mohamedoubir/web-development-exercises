class Livre:
    nom_bibliotheque = "mktaba"
    nombre_livres = 0

    def __init__(self, titre, auteur):
        self.__titre = titre
        self.__auteur = auteur
        self.__disponible = True
        Livre.nombre_livres += 1

    def get_titre(self):
        return self.__titre

    def get_auteur(self):
        return self.__auteur

    def est_disponible(self):
        return self.__disponible

    def emprunter(self):
        if self.__disponible:
            self.__disponible = False
            return True
        else:
            return False

    def retourner(self):
        self.__disponible = True
    @classmethod
 
    def get_nombre_livres(clsq):
        return f"Nombre total de livres dans la bibliothèque : {clsq.nombre_livres}"
    
class Membre:
    def __init__(self, nom):
        self.__nom = nom
        self.__livre_emprunte = None

    def emprunter_livre(self, livre):
        if self.__livre_emprunte is None:
            if livre.emprunter():
                self.__livre_emprunte = livre
                print(f"{self.__nom} a emprunté : {livre.get_titre()}")
            else:
                print(f"Désolé, '{livre.get_titre()}' est déjà emprunté.")
        else:
            print(f"{self.__nom} doit d'abord rendre son livre actuel.")

    def retourner_livre(self):
        if self.__livre_emprunte:
            print(f"{self.__nom} a rendu : {self.__livre_emprunte.get_titre()}")
            self.__livre_emprunte.retourner()
            self.__livre_emprunte = None
        else:
            print(f"{self.__nom} n'a aucun livre à rendre.")

livre1 = Livre("dernier jour dun condamne", "victor hugo")
livre2 = Livre("1984", "George Orwell")
livre3 = Livre("L'Étranger", "Albert Camus")

membre1 = Membre("amin")
membre2 = Membre("walid")


print(f"Bienvenue à la {Livre.nom_bibliotheque}\n")

membre1.emprunter_livre(livre1) 
membre2.emprunter_livre(livre1)  
membre2.emprunter_livre(livre2)  

print(f"Statut de '{livre1.get_titre()}' : {'Disponible' if livre1.est_disponible() else 'Emprunté'}")

membre1.retourner_livre()     
membre2.emprunter_livre(livre1) 
print(Livre.get_nombre_livres())