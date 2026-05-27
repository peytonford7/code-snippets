// ----------------------------
// User Input and Validation
// ----------------------------

#include <iostream>
using namespace std;

int main() {

    // Declare a variable for user input
    int age;
    string favoriteColor;

    // Ask the user for their age
    cout << "Enter your age: ";
    cin >> age;

    // Basic If Statement for age validation
    if (age < 18) {
        cout << "You are a minor." << endl;
    } else if (age >= 18 && age <= 60) {
        cout << "You are an adult." << endl;
    } else {
        cout << "You are a senior citizen." << endl;
    }

    // Ask the user for their favorite color
    cout << "Enter your favorite color: ";
    cin >> favoriteColor;

    // If Statement to check the favorite color
    if (favoriteColor == "blue" || favoriteColor == "Blue") {
        cout << "Blue is a calm and cool color!" << endl;
    } else if (favoriteColor == "red" || favoriteColor == "Red") {
        cout << "Red is a vibrant and energetic color!" << endl;
    } else if (favoriteColor == "green" || favoriteColor == "Green") {
        cout << "Green represents nature and tranquility!" << endl;
    } else {
        cout << "That's a unique choice!" << endl;
    }

    return 0;
}
