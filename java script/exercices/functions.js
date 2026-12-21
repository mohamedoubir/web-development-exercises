

const rebor=(n)=>{
     if (n==0){
        return 0
    }
   console.log(n)
    
    return rebor(n-1);
 }
 n=parseInt(prompt("enter num"))
 rebor(n)



 rebor1(10)
 function rebor1(n){
     if (n==0){
         return 0
    }
     console.log(n)
     return rebor1(n-1)
 }

 function f(){
     var a=2
 }

 function r(){
     f()
     console.log(a)
 }
 r()

 let a=6
 function main(){
     let a=4
     console.log(a)
 }
 main()
 console.log(a)


 const direBonjour = () => " Bonjour !";
 console.log(direBonjour());

 const double = x => x * 2;
 console.log(double(7));

 const addition1 = (a, b) => a + b;
 const addition2 = (a, b) => {a + b };  //we open thre curly bracets so we have to set ruturn

 console.log(addition1(3, 4));

 console.log(addition2(3, 4));


 const creerPersonne1 = (nom, age) => { nom, age };

 const creerPersonne2 = (nom, age) => ({ "nom": nom, "age": age }); //lorsque on entoure objet width parenthese we got Object(dictionart)

 console.log(creerPersonne1("Alice", 25));
 console.log(creerPersonne2("Bob", 30));


const test1 = function(...arguments){
     console.log(arguments[0]);
 };
 const test2 = (...arguments) => {
     console.log(arguments[0]);
 };
 test1("A", "B", "C");
  test2("X", "Y", "Z");


let course=["pain", "lait", "oeufs"];


course.push("fromage");
console.log(course);

course.unshift("fruits")
console.log(course);

course.pop()
console.log(course);

course.shift()
console.log(course);

course.includes("oeufs")
console.log(course);

course.indexOf("lait")
console.log(course);
