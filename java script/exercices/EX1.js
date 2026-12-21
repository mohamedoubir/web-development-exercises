//EX1

let x = parseInt(prompt("enter a number "))

console.log(x, typeof x)

if (x % 2 === 0) {
    console.log(x, "is pair")
}
else if (x % 2 != 0) {
    console.log(x, "is impair")
}
else {
    console.log("error ")
}


//EX2


let r = 12
switch (r) {
    case 12:
        console.log("YES")
        break
    case 1:
        console.log("NO")
        break
}

//EX3

let a = prompt(" enter a character a,b,c...")
switch (a) {
    case "f":
    case "d":
        console.log("congratulation")
        break
    default:
        console.log("you fall")
}

//EX4

for (let i = 0; i < 10; i++) {
    if (i === 2) {
        continue
    }
    else {
        console.log(i);
        break
    }
}

//EX5

let is = 0
while (is < 10) {
    console.log(is)
    is++
}

//EX6

l = ["python", "java", "php"]

for (let i of l) {
    console.log(i)
}

//EX7


p = ["python", "java", "php"]

for (let i in p) {
    console.log(i)
}

//EX8

const list = []
for (let i = 0; i < 5; i++) {
    list.push(i)
}
console.log(list)

// push == append in python

//EX9

let nr = prompt("enter a number")
let sr = 0
for (let i = 0; i <= n; i++) {
    sr = sr + i
}
console.log("la somme est ", sr)


//EX10

let n = prompt("enter a number")
for (let i = 0; i <= 10; i++) {
    console.log(n, "*", i, "=", n * i)
}


//EX11

for (let i = 10; i > 0; i = i - 1) {
    console.log(i)
}


//EX12

let i = 0
let s = parseInt(prompt("make a number secret"))
while (i <= 3) {
    let n = parseInt(prompt("enter a number betwin 0 and 100"))
    if (n === s) {
        console.log("you found the number congratulation ")
        break
    }
    else if (n < s) {
        console.log("the number is up")

    }
    else if (n > s) {
        console.log("the number is down")

    }
    i++
    if (i == 3) {
        console.log("you fall , you have just 3 try ")
        break
    }
}


//EX13

let t= 50
while (true) {
    if (t % 5 === 0 && t % 7 === 0) {
        console.log("le nombre est ", t)
        break
    }
    t++
}

 //EX14
 
 function my(n){
    let ne=[]
    for (i=0 ;i<n;i++){
        ne.push([parseInt(Math.random()*n),parseInt(Math.random()*n)])

    };
    console.log(ne)

}

my(4)