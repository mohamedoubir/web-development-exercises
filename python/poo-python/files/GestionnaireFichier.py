class GestionnaireFichier:
    def __init__(self,nom):
        self.nom=nom
    def lire(self):
        try:
            with open(self.nom,"r") as f :
                return f.read()
        except Exception as er:
            print(er)
        
    def liree(self):
        numero_ligne_cible = int(input("enter ligne number"))
        ligne_trouvee = None
        try:
            with open(self.nom, "r", encoding="utf-8") as f:
                for i, ligne in enumerate(f, 1):
                        if i == numero_ligne_cible:
                            ligne_trouvee = ligne
            if ligne_trouvee:
                print(f"Ligne {numero_ligne_cible} : {ligne_trouvee.strip()}")
            else:
                print(f"Le fichier a moins de {numero_ligne_cible} lignes.")
        except TypeError as er:
            print(er)

    def ecrire(self):
        try:
            contenu=input("entrer votre contnue : ")
            with open(self.nom ,"w+" , encoding="utf-8") as f:
                if self.nom:
                    f.write(contenu)
        except Exception as er:
            print(er)
    def apendn(self):
        try:
            contenu=input("entrer votre contnue : ")
            with open(self.nom ,"a" , encoding="utf-8") as f:
                if self.nom:
                    f.write(contenu)
        except Exception as er:
            print(er)

    def rechercher(self):
        try:
            with open(self.nom, "r", encoding="utf-8") as f:
                contenu=input("entrer votre chaine de caractere : ")
                for i, ligne in enumerate(f,1):
                    if ligne==contenu:
                        print(f"i existe dans le fichier dans {i} ==> {ligne}")
                        break
                else:
                    print("ce contenu nexiste pas dans le fichier ")               
        except FileExistsError as er:
            print(er)

    def compteur(self):
        i=0
        with open(self.nom, "r", encoding="utf-8") as f:
            for ligne in f:
                i=i+1
            print(f"le nombre de ligne dans le fichier {self.nom} est ==> {i}")
    def remplacer(self):
        try:
            contenu=input("entrer le text existe dans le fichier  : ")
            contenun=input("entrer nouveu text : ")
            with open(self.nom, "r", encoding="utf-8") as f:
                fi=f.read()

                if contenu in fi:
                    nouveau_contenu = fi.replace(contenu,contenun)
                else:
                    print("ce contenu nexiste pas ")
            with open(self.nom, "w", encoding="utf-8") as f:
                f.write(nouveau_contenu)            
        except FileExistsError as er:
            print(er)
