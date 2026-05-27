//Create New Object
let myObject = new Object({color: "blue", size: "medium"});

//Access Properties
let myColor = myObject.color;
let mySize = myObject["size"];

//Change Properties
let redObject = new Object({color: "red", size: "large"});
redObject.color = "blue";

//Person Object
const myPerson = {firstName:"John", lastName:"Doe"};

//Array Object
const people = ["John", "Peyton", "Jane"];

//Date Object
const date = new Date("2026-04-19");

//Object Methods
const printObject = {
    info: "Hello World!",
    printInfo: function() {
        console.log(this.info);
        return this.info;
    }
};


//Object Constructor
function Person(first, last, age) {
    this.firstName = first;
    this.lastName = last;
    this.age = age;
}

//Construct New Object
const me = new Person("Peyton", "Ford", 24);

//Display Properties with Loop
console.log("Printing Person: ")
for (let x in me) {
    console.log(this.x);
}

//Create Array from Object
const myProps = Object.values(me);

//Stringify Array
let propertyString = myProps.toString();
let JSONString = JSON.stringify(me);
