class Film:
    nbfilms=0
    def __init__(self, titre:str , realisateur:str , duree:float):
        self.titre=titre
        self.realisateur=realisateur
        self.duree=duree
        Film.nbfilms+=1
    def afficher(self):
        print("titre:", self.titre , "realisateur:" , self.realisateur , "duree:" , self.duree)    
    @classmethod
    def get_nbfilms(cls):
        return cls.nbfilms   
    def calcul_tarif(self):
        return 3
class FilmExclusif(Film):
    def __init__(self, titre, realisateur, duree, tarif_special):
        super().__init__(titre, realisateur, duree)
        self.tarif_special = tarif_special
    def calcul_tarif(self):
        return self.tarif_special
    def offre_speciale(self, remise):
        self.tarif_special -= remise
        if self.tarif_special < 0:
            self.tarif_special = 0
class Abonne:
    def __init__(self, nom, solde):
        self.nom = nom
        self.solde = solde
        self.films_visionnes = []
    def recharger(self, montant):
        self.solde += montant
        print("Solde après recharge :", self.solde) 
    def visionner(self, film):
        tarif = film.calcul_tarif()
        if self.solde >= tarif:
            self.solde -= tarif
            self.films_visionnes.append(film.titre)
            print(self.nom, "a regardé :", film.titre)
            print("Solde restant :", self.solde)
        else:
            print("Solde insuffisant")               
film1 = Film("Titanic", "James Cameron", 195)
film2 = FilmExclusif("Avengers Endgame","Russo Brothers",181, 8)            
film3 = FilmExclusif( "Interstellar", "Christopher Nolan", 169, 6)
film3.offre_speciale(2)
abonne1 = Abonne("Salwa", 5)
abonne1.recharger(10)
abonne1.visionner(film1)
abonne1.visionner(film2)
abonne1.visionner(film3)
print("Films visionnés :")
print(abonne1.films_visionnes)
print("Nombre total de films :")
print(Film.get_nbfilms())