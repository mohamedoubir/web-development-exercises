class film:
    nombre_films = 0
    
    def __init__(self,titre,realisateur,anne):
        self.__titre=titre
        self.__realisateur=realisateur
        self.__anne=anne
        self.__indice=False
        film.nombre_films+=1
    def attribuer_note(self, note) :
        if 0 <= note <=5:
            self.note=note
        else:
            print(" the note should be betwin 0 AND 5")
    def  get_titre(self) :
        return self.nouveau_titre
    def  get_note(self) :
        return self.note
    def afficher_infos(self):
        print(" ---> le nom de film ",self.__titre, "le réalisateur de film ",self.__realisateur," l'anné de production", self.__anne, )
        print("-> la note est ",self.get_note()) 
    def  set_titre(self, nouveau_titre):
        self.__titre=nouveau_titre
    def marquer_comme_vu(self):
        self.__indice=True
    def est_vu(self):
        return self.__indice
        
film1=film("Inception ","Christopher Nolan",2010)
film2=film("Le Seigneur des Anneaux ","Peter jackson",2001)
film3=film("Interstellar","Christopher Nolan",2014)



print(film1.est_vu())
film1.marquer_comme_vu()
print(film1.est_vu())

# film1.attribuer_note(5)
# film2.attribuer_note(5.0)
# film3.attribuer_note(4.8)
# film1.set_titre(" The Dream")
# film2.set_titre("REDER")
# film3.set_titre(" SPIDER")

# film1.afficher_infos()
# film1.marquer_comme_vu()
# film2.afficher_infos()
# film2.marquer_comme_vu()
# film3.afficher_infos()
# film3.marquer_comme_vu()
# #film1.marquer_comme_vu()
# print(f" il ya maintenant {film.nombre_films} film")