// ----------------------------
// References, Structures, Enumeration, and Unions
// ----------------------------

#include <iostream>
using namespace std;

// Structure Definition
struct Person {
    string name;
    int age;
};

// Union Definition
union Data {
    int i;
    float f;
    char c;
};

// Enumeration Definition
enum Color { Red, Green, Blue };

int main() {
    // References
    int a = 10;
    int& ref = a;
    cout << "Original Value: " << a << endl;
    ref = 20;  // Modify via reference
    cout << "Modified Value using Reference: " << a << endl;

    // Structure
    Person person1 = {"Alice", 30};
    cout << "Person Name: " << person1.name << ", Age: " << person1.age << endl;

    // Union
    Data data;
    data.i = 10;
    cout << "Union Integer: " << data.i << endl;
    data.f = 3.14f;
    cout << "Union Float: " << data.f << endl;  // Note: this overwrites the previous value

    // Enumeration
    Color myColor = Blue;
    if (myColor == Blue) {
        cout << "The selected color is Blue!" << endl;
    }

    return 0;
}
