// ----------------------------
// Functions
// ----------------------------

#include <iostream>
using namespace std;

// Function Declaration
int add(int a, int b) {
    return a + b;
}

// Default Argument Function
void greet(string name = "Guest") {
    cout << "Hello, " << name << "!" << endl;
}

// Function with Pass by Value
void byValue(int x) {
    x = x * 2;
    cout << "Inside byValue function: " << x << endl;
}

// Function with Pass by Reference
void byReference(int &x) {
    x = x * 2;
    cout << "Inside byReference function: " << x << endl;
}

// Function with Pass by Pointer
void byPointer(int *x) {
    *x = *x * 2;
    cout << "Inside byPointer function: " << *x << endl;
}

int main() {
    // Using Function with Return Value
    int sum = add(10, 5);
    cout << "Sum of 10 and 5: " << sum << endl;

    // Using Default Argument
    greet();
    greet("Alice");

    // Pass by Value
    int val = 10;
    byValue(val);
    cout << "Value after byValue function: " << val << endl;

    // Pass by Reference
    int refVal = 10;
    byReference(refVal);
    cout << "Value after byReference function: " << refVal << endl;

    // Pass by Pointer
    int ptrVal = 10;
    byPointer(&ptrVal);
    cout << "Value after byPointer function: " << ptrVal << endl;

    return 0;
}
