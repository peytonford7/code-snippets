// ----------------------------
// Loops
// ----------------------------

#include <iostream>
using namespace std;

int main() {

    // For Loop
    cout << "For Loop Output: ";
    for (int i = 1; i <= 5; ++i) {
        cout << i << " ";
    }
    cout << endl;

    // While Loop
    int count = 1;
    cout << "While Loop Output: ";
    while (count <= 5) {
        cout << count << " ";
        count++;
    }
    cout << endl;

    // Do-While Loop
    int num = 1;
    cout << "Do-While Loop Output: ";
    do {
        cout << num << " ";
        num++;
    } while (num <= 5);
    cout << endl;

    cout << "Improved For Loop Output: ";
    // Improved For Loop
    for (int i = 1; i <= 5; ++i) {
        cout << i << " ";
    }
    cout << endl;

    return 0;
}
