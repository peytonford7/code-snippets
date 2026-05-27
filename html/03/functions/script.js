//Basic Function Syntax
function name(first, last) {
    //execute code
    return first + " " + last;
}

//Call Basic Function
let myName = name("Peyton", "Ford");

//Function Used as a Variable
let sayName = "My name is " + myName;

//Return a Function
let myNameFunction = name;

//Arrow Function
myFunction = function(a, b) {return a * b}
myFunction = (a, b) => a * b;

let example = function() {
    return "Example 1";
}
example = () => {
    return "Example 2";
}
example = () => "Example 3";
example = (thisExample) => thisExample;
example = thisExample => thisExample;

//Rest Parameter
function sumRest(...args) {
    let sum = 0;
    for (let x of args) sum += x;
    return sum;
}

let sumOfRest = sumRest(1, 2, 3, 4, 5);

//Arguments Object
function sumArgs() {
    let sum = 0;
    for (let i = 0; i < arguments.length; i++) {
        sum += arguments[i];  
    }
    return sum;
}

let sumOfArgs = sumArgs(1, 2, 3, 4, 5)

