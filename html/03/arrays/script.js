//Array object
let myArray = ["This", "is", "an", "array", "of", "strings"];
let multiLine = [
                    'This',
                    'array',
                    'has',
                    'multiple',
                    'lines'                    
                    ];

//Access Values
let firstElement = myArray[0];
let lastElement = myArray[myArray.length - 1];

//Change Values
let nameChange = ["Peyton", "Ford"];
nameChange[0] = "Steve";

//Array to a String
let myString = myArray.toString();

//Array is an Object
let object = typeof([1, 2, 3]);

//Objects in an Array
let objectArray = [Date.now, [1, 2, 3], {firstName: "Peyton", lastName: "Ford"}];

//Array Properties and Methods
let unsorted = [9, 8, 4, 5, 7, 2, 1];
let sorted = unsorted.sort();

//Loop Through an Array
console.log("Traversing Array: ")
let traverse = [1, 2, 3, 4, 5, 6];
for (let i = 0; i < traverse.length; i++) {
    console.log(traverse[i] + " ");
}

//Create Array Using Loop
console.log("Creating Array: ")
let looped = new Array(10);
for (let i = 0; i < looped.length; i++) {
    console.log(looped[i] + " ")
}
