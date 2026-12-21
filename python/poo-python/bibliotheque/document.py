from abc import ABC, abstractmethod


class Document(ABC):
    def __init__(self, titre, auteur, annee_publication):
        self.__titre = titre
        self.__auteur = auteur
        self.__annee_publication = annee_publication

    def afficher_infos(self):
        print(f"Titre: {self.__titre}")
        print(f"Auteur: {self.__auteur}")
        print(f"Année de publication: {self.__annee_publication}")

    @abstractmethod
    def calculer_frais_retard(self, jours_retard):
        pass
