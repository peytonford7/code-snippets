// ----------------------------
// Arrays, Strings, and Pointers
// ----------------------------

#include <iostream>
#include <string>
using namespace std;

int main() {
    // Arrays
    int numbers[5] = {1, 2, 3, 4, 5};

    cout << "Array Elements: ";
    for (int i = 0; i < 5; ++i) {
        cout << numbers[i] << " ";
    }
    cout << endl;

    // String
    string greeting = "Hello, C++!";
    cout << "Greeting: " << greeting << endl;

    // Pointer
    int num = 10;
    int* ptr = &num;

    cout << "Pointer Value: " << *ptr << endl;
    cout << "Pointer Address: " << ptr << endl;

    // Array of Pointers
    string names[3] = {"Alice", "Bob", "Charlie"};
    string* ptrNames = names;

    cout << "Names in Array using Pointer: ";
    for (int i = 0; i < 3; ++i) {
        cout << *(ptrNames + i) << " ";
    }
    cout << endl;

    // Pointer to a String
    string* ptrToStr = &greeting;
    cout << "String through Pointer: " << *ptrToStr << endl;

    return 0;
}
