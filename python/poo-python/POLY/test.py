"""
class Personne:
    def __init__(self ,ages , name , city):
        self.nom=name
        self.age=ages
        self.ville=city
    def affichage(self):
        print(f" la ville est : {self.ville} l'age est : {self.age} le nom est : {self.nom}")
persone1=Personne(12,"MOHAMED", "MARRAKECH")
persone1.affichage()
persone2=Personne(4,"AYMAN", "CASA")
persone2.affichage()
persone3=Personne(17,"KHALID", "TANGER")
persone3.affichage()


class Voiture:
    def __init__(self,marque,model,anne,couleur):
        self.marque=marque
        self.model=model
        self.anne=anne
        self.color=couleur
    def afiche(self):
        print(f"la marque {self.marque} le model {self.model} l'anne {self.anne} le couleure {self.color}")
v1=Voiture("dacia","dacialogan",2010,"gold")
v1.afiche()
v2=Voiture("FORD","FORDTRAFIC",2019,"RED")
v2.afiche()

class Etudiant:
    def __init__(self, nom, prenom, numero_etudiant,note):

        self.name=nom
        self.lastname=prenom
        self.number=numero_etudiant
        self.note=note
    def affiche(self):

        y=(f" {self.name}   {self.lastname}    {self.number}    {self.note}")
        print(y) 
    

y=Etudiant("oubir","ali",123,16)
z=Etudiant("AYMAN","ali",123,18)
k=Etudiant("ahmed","ali",1234,10)
y.affiche()  
z.affiche()
k.affiche()
li=[y,z,k]
ma=li[0]
for i in  li:
    if i.note >ma.note:
        ma=i

print(ma.note)
        


class rectangle:
    def __init__(self,longueur,largeur):
        self.longueur=longueur
        self.largeur=largeur
    def affiche(self):
        p=2*self.largeur + 2*self.longueur
        print(f"le peremetrie est {p}")
r1=rectangle(20,10)
r2=rectangle(40,34)
r1.affiche()
r2.affiche()



s=[]
class comptebancaire:
    def __init__(self,titulaire,solde):
        self.titulaire=titulaire
        self.solde=solde
    def depposer(self):
        self.solde=input("deposer")
        s.append(self.solde)
    def  retirer(self):
        self.titulaire=input("retirer")
        s[0]-self.titulaire
    def affiche(self):
        print(f"solde {s}")
c=comptebancaire(15,0)
c.depposer
c.affiche




class employe:
    compteur_employes=0
    def __init__(self,nom,salaire):
        self.nom=nom
        self.salaire=salaire
        employe.compteur_employes+=1
    def get_salaire (self):
        return self.salaire
    def  set_salaire(self, nouveau_salaire):
        if nouveau_salaire>0:
            self.salaire=nouveau_salaire """

