//EX1

const multiplier = (x, y) => (x * y)
let result = multiplier(4, 7)
console.log(result)

//EX2

const c = () => 5;
console.log(c())


//EX3

const d = () => { return 5; }
console.log(d())

//EX4


const e = (x, y) => x + y;
console.log(e(2, 6))

//EX5

const f = x => y => x + y;
console.log(f(2))

//EX6

function inc() {
  let i = 0;
  function incf() {
    return i++
  };

  return incf();
}

console.log(inc())
console.log(inc())


console.log(inc())
console.log(inc())
console.log(inc())


//EX7

let stock = [5, 12, 3, 8, 0, 7, 15, 2, 0, 10]
let s = stock
  .filter(x => x != 0)
  .map(x => x * 2)
  .reduce((s, n) => s + n)
console.log(s)
let p = stock.push(20)
console.log(stock)
let r = stock.shift()
console.log(r)
let i = stock.includes(0)
console.log(i)
console.log("===", stock)
let sl = stock.slice(0, 3);
console.log(sl)


