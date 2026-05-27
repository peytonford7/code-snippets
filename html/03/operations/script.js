//Simple Assignment Operator
let a = 1;

//Addition Assignment Operator
let b = 2;
b += 1;

//Logical AND Operator
//If first value is true, then second value is assigned
let c = 0;
c &&= 10;

//Logical OR Operator
//If first value is false, then second value is assigned
let d = 0;
d ||= 10; 

//Nullish Coalescing Assignment Operator
//If the first value is null, then second value is assigned
let e = 0;
e ??= 10;

//Spread Operator
let f = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10];
let min = Math.min(...f);
let max = Math.max(...f);

//Comparison Operator
let truth = 1 == 1;
let falsehood = 1 == 2;

//Comparing Types
let sameType = "2" === "2";
let differentType = "2" === 2;
let whatType = typeof(2);

