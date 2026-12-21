class Employe:
    def __init__(self,nom,salaire):
        self.__nom=nom
        self.__salaire=salaire

    def afficher_infos(self):
        return f" nom : {self.__nom} salaiire : {self.__salaire}"

class Manager(Employe):
    def __init__(self, nom, salaire,departement):
        self.departement=departement
        super().__init__(nom, salaire)
    def afficher(self):
        return super().afficher_infos() + f" departement {self.departement}"
    
Employe1=Employe("ahmed",12000)
Manager1=Manager("sara",8000,"informatique")
print(Employe1.afficher_infos())
print(Manager1.afficher())
        