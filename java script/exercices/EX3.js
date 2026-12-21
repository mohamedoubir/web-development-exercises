//EX1

// etoile exercice

for (let i = 1; i < 10; i++) {
    let starts = ""
    for (let j = 1; j <= i; j++) {
        starts += "*"
    }
    console.log(starts)
}

//EX2


let nT = prompt("enter a number ")
if (nT == 1) {
    console.log("le nombre ", nT, " est premier")
}
if (nT == 2) {
    console.log("le nombre ", nT, " est premier")

} if (nT == 3) {
    console.log("le nombre ", nT, " est premier")
}
for (let i = 2; i <= Math.sqrt(nT); i++) {
    if (nT % i == 0) {
        console.log("le nombre ", nT, "n'est pas un nombre premier")
        break
    }
    console.log("le nombre ", nT, " est premier")
    break
}

//EX3


let k = parseInt(prompt("set number : "))
while (k != 1) {
    if (k % 2 === 0) {
        k = k / 2
        console.log(k)
    }
    else {
        k = k * 3 + 1
        console.log(k)
    }

}

//EX4

let min = -Infinity   // ON PEUT UTILIER -INFINITY
let max = Infinity   // ON PEUT UTILIER INFINITY
let pre = true
let n = prompt("enter num ")
while (true) {
    console.log(n)
    if (n == "stop") {
        console.log("undifined")
        break //WHILE (true ){,,,,,,,} tres simple
    }
    else {
        let a = parseInt(n)
        if (pre) {
            max = a
            min = a
            pre = false

        }
        if (a <= min) {
            min = a
        }

        if (a >= max) {
            max = a
        }
        n = prompt("enter num ")

    }
}

console.log("le max est ", max, "le min est ", min)
alert(" le max est " + max + "\net le min est " + min);


//EX5

function hu(name) {
    return name + 12

}
console.log(hu("ali"))
