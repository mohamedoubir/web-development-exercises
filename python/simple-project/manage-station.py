station1="ait ourir"
station2="bab ghmat"
station3="bab dkala"

t1=[] 
t2=[]
gone=0
u=2
max(t1,t2)==u/2
if station1=="ait ourir":
    print(" ---station 1---")
    for i in range(1,u+1,1):
        y=input("qui il est votre orientation ?? ")
        x=input("est ce que tu fumme ?? ")
        per="persone "+str(i)
        if y==station2 or y==station3 and x=="oui":
            t1.append(per)
        elif y==station2 or y==station3 and x=="non":           
            t2.append(per)
        else:
            print(" c'est pas ma direction ")
    print(f" il ya t'il de place --------> {t1,t2}   tout est plein sorry ")
    if station2=="bab ghmat":




        print(" ---station 2---")

        gone=int(input("combient de persone sorti "))
        answer=int(input("wagon 1 -OU- wagon 2 :"))
        if answer== 1:
            for i in range(1,gone,1):
                y=t1[i]
                print(y)
                t1.pop(y)
        elif answer==2:
            for i in range(1,gone,1):
                z=t2[i]
                t2.pop(z)
        print(t1,t2)
        print(gone," place libre pour reservee ")
        for i in range(u+1,u+1+gone,1):
            y=input("qui il est votre orientation ?? ")
            x=input("est ce que tu fumme ?? ")
            per="persone "+str(i)
            if  y==station3 and x=="oui":
                t1.append(per)
            elif y==station3 and x=="non":           
                t2.append(per)
            else:
                print(" c'est pas ma direction ")
        print(f" il ya t'il de place --------> {t1,t2}   tout est plein sorry ")


        if station3=="bab dkala":
            gone=int(input("combient de persone sorti "))
            answer=int(input("wagon 1 -OU- wagon 2 "))
            if answer== 1:
                for i in range(1,gone,1):
                    y=t1[i]
                    t1.remove(y)
            else:
                for i in range(1,gone+1,1):
                    z=t2[i]
                    t2.remove(z)
            print(t1,t2)
            print(gone," place libre pour reservee ")
            print(" ---station 3---")
            answer=int(input("wagon 1 -OU- wagon 2 "))
            if answer== 1:
                for i in range(1,gone,1):
                    print(t1[i])
                    t1.remove(y)
            else:
                for i in range(1,gone+1,1):
                    z=t2[i]
                    t2.remove(z)
            print(t2,t1)
            print(gone," place libre pour reservee ")
            gone1=int(input("combient de persone sorti "))
            print(gone1," place libre pour reservee ")
            for i in range(u+1+gone,u+1+gone+gone1,1):
                y=input("qui il est votre orientation ?? ")
                x=input("est ce que tu fumme ?? ")
                per="persone "+str(i)
                if  y==station1 and x=="oui":
                    t1.append(per)
                elif y==station1 and x=="non":           
                    t2.append(per)
                else:
                    print(" c'est pas ma direction ")
            print(f" il ya t'il de place --------> {t1,t2}   tout est plein sorry ")




