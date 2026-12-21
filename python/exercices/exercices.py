"""docstring == commentaire 
pour affiche le comentaire print(namedefonction.-doc-)
help(nomdefonction)"""

#EX1
a=int(input("enter UN nombre : "))
for i in range(0,11,1):
    print(a,"*",i,"=",a*i)
'''for i in range(start,end,pas)'''

#EX2
for name in "ali":
    print(name)

#EX3
s=0
x=int(input("enter le nombre n : "))
for i in range(x+1):
    s+=i
print("la somme est ",s)

#EX4

s=0
n=int(input("enter un nombre n : "))
for i in range(n+1):
    if i%2==0:
        s-=i
    else:
        s+=i
print("la somme est : ",s)       


#EX5

n=5
for i in range(0,n+1,1):
    print("*"*i,end="\n")      


#EX6
for i in range(5,0,-1):
    print("*"*i)
for i in range(0,5,1):
    print("i"*i) 
print("")        
for i in range(5,0,-1):
    print("*"*i)  


#EX7
N=int(input("entrer le nombre N : ")) 
f=1
for i in range(1,N+1,1)  :
    f=f*i 
print("le factorielle est : ",f)    



#EX8
ma=0
mi=100
print("le max et le min  CHOISIR LES NOMBRE entre (0--100) ET( 0>NOMBRE) ET (0<NOMBRES)")
for i in range(10):
    n=int(input("entre un nombre "))
    if n > ma:
        ma=n
    if n < mi:
        mi=n
print(f"le max est : {ma} le min est : {mi}")      


#EX9
tab=[]
for i in range(5):
    n=int(input(f"entrer le nombre {i+1} : "))
    tab.append(n)
print("le max est", max(tab)) 
print("le min est ",min(tab))    


#EX10
g="dev103"
for i in g:
    print(i)


#EX11
for i in range(len("dev103")):
    print(i)

#EX12
  
lis=[1,2,3,4,5,6,7,8,9]
for i in lis:

    if i==4:
        continue
    elif i==8:
        break
    print(i)


#EX13
for i in range(5,0,-1) :
    for j in range(i):
        print("*",end=" ")
    print() 



#EX14
for i in range(0,6,1):
    for j in range(1,i+1,1):
        print("*",end="")
    print()

#EX15

def somme(n:int)->int:
    
    if n == 1:
        return n
    
    return n+somme(n-1)
 

n = int(input("entrer un nombre n  : "))
print(somme(n))


#EX16
''' suite de febonoci'''

def Un(n:int)->int:
    if n== 0:
        return 0
    if n== 1:
        return 1

    return Un(n-1)+Un(n-2)
n=int(input("entrer le nombre "))
print(Un(n)) 

#EX17

def Vn(n:int)->int:
    if n== 0:
        return 4
    if n>0:
        return 5*Vn(n-1)+9
    else:
        return print("error , try to set a number hight ")
'''return == break si on routoune une valeur numerique pas un appell de fonction def '''

n=int(input(" V(n == ?? ): "))
print(Vn(n))



#EX18

def clcul(x:int,y:int)->float:
      v=(x+y)/2
      return v
res=clcul(y=12,x=5)
print(res)

#EX19

def fact(n:int)->int:
    f=1
    for i in range(1,n+1,1):
        f=f*i
    return f
q=int(input("entre le nombre  "))

print(fact(q))

#EX20

def fa(n:int)->int:
    if n==0:
        return 1
    else:
        return n*fa(n-1)
r=int(input("   :  "))
print(fa(r))


#EX21

def myfun(n):
    return lambda a : a*n
mydoub=myfun(2)
print(mydoub(12))


#EX22

import random
t1=[]
t2=[]
n=int(input(" la taille "))
for i in range(n):
    t2=[random.randint(0,100) for i in range(n)]
    t1.append(t2)
maxt=0
mint=100
for i in range(n):
    for j in t2:
        if j<mint:
            j=mint 
        if j>maxt:
            j=maxt
print(t1)
print(f"max est {maxt} min est {mint}")


#EX23


t=[]
c=0
for i in range(0,10,1) :
    n=int(input("inserer les nombre dans le tableau  "))
    t.append(n)
print(t)
k=int(input("enter un nombre "))
for i in range(0,10,1):
    if t[i]==k:
         c=c+1

print(c)


#EX23

'''autre methode simple '''

t=[]
c=0
n=int(input("enter the size of the tables "))
for i in range( 0,n,1):
    l=int(input(f" remlir la {i+1} case de tableau  "))
    t.append(l)
k=int(input("entre un nombre "))
for j in range( 0,n,1):
     if t[j] == k:
        c=c+1
        '''on peux utiliser c=t.count()'''
         
print(c)


#EX24

n=int(input("entrer la taille de list : "))
a=[]
for i in range(n):
    t=int(input("remplir le tableau : "))
    a.append(t)

    '''a.append(t) ou a.insert(i,t)'''


#EX25

x=int(input("enter le nombre à supprimé : "))

for i in range(n):
    if a[i]==x:
        a.remove(a[i])

        '''a.pop(i) ou a.remove(a[i]) ou del a[i]'''

print("suprimé avec sucsess ")


#EX26

'''on utilise aussi '''
i=0
while i < len(a):
    if a[i]==x:
        a.pop(i)
        print(" supprime avec sucsess ")
    i=i+1
print(a)


#EX27

'''some de i*j'''

table=[1,1,1,1]
t=[2,7,0]
s=0
for i in table:
    for j in t:
        s=s+i*j
print(s)


#EX28

def f(n:int)->int:
    if n==0:
        return 0
    else:
        return n+f(n-1)

print(f(3))

#EX29

def fa(n:int):
    f=0
    for i in range(n,0,-1):
        f+=i
    return f

n=int(input("enter num "))
print(fa(n))


#EX30

i=0
while i<100:
    x=lambda n:n%2==0
    n=int(input(" NUM "))
    print(x(n))
    if i==10:
        break
    else:
        i=i+1


#EX31


import random
t1=[]
t2=[]
for i in range(1,3,1):
    for j in range(1,3,1):
        t2.append(random.randint(0,10))
    t1.append(t2)
print(t1)

#EX32

# Crée une liste des carrés de 0 à 4
carres = [x**2 for x in range(5)]
# Crée une liste des nombres pairs
pairs = [x for x in range(10) if x % 2 == 0]   
print(pairs)
print(carres)

#EX33

t3=[]
for i in range(10):
    if i%2==0:
        t3.append(i) 
print(t3)
    

#EX34

t=[]
for i in range(5):
    j=i**2
    t.append(j)
print(t)

print(t)

#EX35

a=int(input("entre la valeur de a "))
b=int(input("entre la valeur de b "))


if a<0 and a>0:
    x=(-b/a)
    print(x)
else:
    print("erreur")    

