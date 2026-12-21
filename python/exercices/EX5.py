#EX1

li=[3,8,7,1,2,4]

def buble_sort(aray):
    n=len(aray)
    swap=True
    while swap:
         swap=False
         for i in range(1,n):
            
             if aray[i-1] > aray[i]:
                 aray[i-1],aray[i]=aray[i],aray[i-1]
                 swap=True
buble_sort(li)
print(li)

#EX2

n=12
print(n)
while n!=1:
     if n%2==0:
        n=n/2
        print(n)
     else:
        n=n*3+1
        print(n)

#EX3

a=int(input("MIN "))   
b=int(input("MAX "))   

while a<b:
     print(a)
     a=a+1



#EX4

import json

while True:
    n=input("entre nom : ")
    p=input("entre prenom : ")
    a=int(input("entre age : "))
    x=[{"name":n,"prenom":p,"age":a}]
    
    with open("g.json" ,"w", encoding="utf-8")as  f:
        json.dump(x, f, indent=4, ensure_ascii=False)

    with open("g.json","r", encoding="utf-8") as f:
         print(f.readlines())


