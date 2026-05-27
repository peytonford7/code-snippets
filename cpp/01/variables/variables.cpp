// ----------------------------
// Variables and Operators
// ----------------------------

#include <iostream>
using namespace std;

int main() {

    // Define Variables
    int year = 2025;
    float temperature = 72.5f;
    double price = 19.99;
    bool isAvailable = true;
    char grade = 'A';
    string title = "Variables and Operators in C++";

    // Basic Output
    cout << "Year: " << year << endl;
    cout << "Temperature: " << temperature << " F" << endl;
    cout << "Price: $" << price << endl;
    cout << "Is Available: " << (isAvailable ? "Yes" : "No") << endl;
    cout << "Grade: " << grade << endl;
    cout << "Title: " << title << endl;

    // Operators
    int a = 10, b = 5;
    cout << "Addition: " << (a + b) << endl;
    cout << "Subtraction: " << (a - b) << endl;
    cout << "Multiplication: " << (a * b) << endl;
    cout << "Division: " << (a / b) << endl;
    cout << "Modulus: " << (a % b) << endl;

    return 0;
}
