t=[None]*60
nplaceF=30
nplaceNF=30
while nplaceF>0 or nplaceNF>0:
    print("menu      >> ")
    print("reserver")
    print("arreter")
    print("presenter ")
    print("sortir")
    choix=input("choisir un ")
    if choix=="reserver":
        nom=input("votre nom ")
        typeclient=input(" fummeur ou non ")
        if typeclient=="oui":
            if nplaceF>0:
                for i in range(0,30):
                    if t[i]is None:
                        t[i]=nom
                        nplaceF-=1
                        print(f"reserver dans {i+1}")
                        break
            else:
                print("pas de place de fummeur")
        elif typeclient=="non":
            if nplaceNF>0:
                for i in range(30,60):
                    if t[i] is None:
                        t[i]=nom
                        nplaceNF-=1
                        print(f"reserver dans {i+1}")
                        break
            else:
                print("pas de place de non fummeur")
        else:
            print(" taber oui ou non ")

    elif choix=="arreter":
        nom=input("quel est votre nom pour arreter ")
        trouve=False
        for i in range(60):
            if t[i]==nom:
                trouve=True
                t[i]=None
                if i<30:
                    nplaceF+=1
                elif i>=30:
                    nplaceNF+=1
                print("arreter la reservation")
        if not trouve:
            print(" votre nom pas correcte ")  
    elif choix=="presenter":
        for i in range (60) :
            if t[i]is None:
                print(f" la place {i+1} vide ")
            else:
                print(f"la place {i+1} est reserver {t[i]}")
                
    elif choix=="sortir":
        print("by ")  
        break
    else:
        print("le choix est faut")
    print(t)
    if nplaceF==0 and nplaceNF==0:
        print("le train est plein")


            
