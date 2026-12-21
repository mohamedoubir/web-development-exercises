#EX1

import random
num=random.randint(12,30)
print(num)
num2=random.random()*5
print(num2)

#EX2

import random
print("welcome to the game of head/tails")
input(" star enter --")
l=random.randint(0,1)
if l==0:
    print(" you get ----> tails")
else:
    print(" you get ----> head")

class_a=["ahmed","ali","brhim","omar"]
class_b=["farah","sana","kawtar","salma"]
#class_a.extend(class_b)
students=class_a+class_b
students.remove(class_b[0])
print(students)

#EX3

import random
t1=[]
t2=[]
min=100
max=0
n=int(input("entrer la taile de tableau "))
for i in range(n):

    t2=[random.randint(0,100) for i in range(n)]
    t1.append(t2)
    for i in range(n):
        if t2[i]< min:
            min=t2[i]
        if t2[i]>max:
            max=t2[i]
    
print(t1)
print(f"le min de la liste 2D EST {min}")
print(f"le max de la liste 2D EST {max}")


#EX4

def myfun(n,b):
    if n==b:
        print("you won")
        print("you won  ")

    else:
        print("you faill")

o=int(input("enter a number "))
p=int(input("enter a number "))

myfun(o,p)


#EX5

li=[1,2,3,4,5]

for i in li:
    print(i)

import random
t=[]
l=[]
for i in range(5,0,-1):
    l=[random.randint(0,5) for j in range(i)]
    
    t.append(l)
    print("")
print(t)


#EX6

li=[1,2,3,4,5,6,7,8,9,10,11,12,13,14,15]
l=lambda x :  x%2!=0
j=list(filter(l,li))
j.pop()
print(j)


#EX7

sr={"ahmed","ali","maroane"}
#print(sr.pop())
sr.update(["ayman"])
print(sr)


#EX8

di={
    "name":"ali",
    "age":6,
}
di.update({"contry":"morocco"})
di.popitem()
di["ui"]=2
print(di)


#EX9

x=15
def main():
    global x
    x=x+1
    return x
x=main()
print("x :",x)

#EX10

p=0
while p>=0:
    n=float(input("enter num : "))
    o=input("enter the operator : ")
    b=float(input("enter num : "))
    if o=="+":
      print(n+b)
    elif o=="-":
      print(n-b)
    elif o=="/":
      print(n/b)
    elif o=="MOD":
      print(n%b)
    elif o=="DIV":
      print(n//b)
    elif o=="*":
      print(n*b)
    if 1+1==2:
      break



#EX11

import random
sec=random.randint(1000 ,9999)
num=int(input("enter nomber "))
if len(str(num))!=4 :
    print("please enter 4 digit ")
elif sec==num:
    print(" sucsess pin code matched ")
else:
    print("failure chance ")
