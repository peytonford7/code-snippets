// ----------------------------
// Conditional Statements
// ----------------------------

#include <iostream>
using namespace std;

int main() {
    int age = 20;

    // If-else Statement
    if (age >= 18) {
        cout << "You are eligible to vote!" << endl;
    } else {
        cout << "You are not eligible to vote yet." << endl;
    }

    // Nested if-else
    int score = 85;
    if (score >= 90) {
        cout << "Grade: A" << endl;
    } else if (score >= 75) {
        cout << "Grade: B" << endl;
    } else if (score >= 60) {
        cout << "Grade: C" << endl;
    } else {
        cout << "Grade: D" << endl;
    }

    // Switch-case
    char grade = 'B';
    switch (grade) {
        case 'A':
            cout << "Excellent!" << endl;
            break;
        case 'B':
            cout << "Good job!" << endl;
            break;
        case 'C':
            cout << "Well done!" << endl;
            break;
        case 'D':
            cout << "Needs improvement." << endl;
            break;
        default:
            cout << "Invalid grade!" << endl;
    }

    return 0;
}
