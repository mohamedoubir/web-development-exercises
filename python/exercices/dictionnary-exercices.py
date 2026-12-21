#EX1

etudiant={
    "name":"ahmed",
    "age":15,
    "note":16,
}   
 
print(etudiant["name"])
etudiant["note"]=18
etudiant.update({"ville":"marrakech"})
del etudiant["age"]
etudiant.pop("note")
print(etudiant)


#EX2

info={
    
    "math":[1,5,7,6,8],
    "athh":[0,1,9,6,9],
    
}
print(filter(info))
print(sorted(info.values()))
print(sorted(info.items()))

#EX3

cont={}
t=["ali","ahmed","ali","ahmed","mohamed"]
for name in t:
    if exit:
        cont[name]= cont.get(name,0)+1
print(cont)

#EX4

etu={
    "na":"x",
    "adre":{
            "vil":"marakech",
            "de":{
                    "age":23,
                    "ad":{"num":45},
                    }
            }
}
print(etu["adre"]["de"]["ad"]["num"])
print(etu.get("adre","none"))


#EX5

''' this code is not corecte try again'''

selector=int(input("enter one of these selector 1 OR 2 OR 3 :---> "))
contact={}
i=1

if selector==1:
    while i>0:
        n=int(input(" + PHONE NUMBER :"))
        s=(input(" + CONTACT NAME :"))
        contact.update({s:n})
        k=int(input("si tu veux sortir cliquer '0'\n sinon cliquer entrer "))
        if k==0:
            break
            
elif selector==2:
    print(contact)
elif selector==3:
    while i>0:
        h=input("entrer le nom ou le numero pour suprimer")
        
        if h==contact[i]:
            contact.pop(h)
        else:
                print("no contact")
        k=input("si tu veux sortir cliquer '0'\n sinon cliquer entrer ")
        if k==0:
            break
        else:
            i+=1
else:
    print("type error enter just 1 OR 2 OR 3")

