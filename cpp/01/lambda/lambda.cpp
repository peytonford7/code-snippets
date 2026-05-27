// ----------------------------
// Lambda Expressions and Functions
// ----------------------------

#include <iostream>
using namespace std;

int main() {
    // Lambda Expression to Calculate Square
    auto square = [](int x) { return x * x; };
    int num = 6;
    cout << "Square of " << num << " is: " << square(num) << endl;

    // Lambda Expression with Parameters
    auto add = [](int a, int b) { return a + b; };
    cout << "Sum of 10 and 5 is: " << add(10, 5) << endl;

    // Lambda Expression with Capture
    int multiplier = 3;
    auto multiply = [multiplier](int x) { return x * multiplier; };
    cout << "Multiplying 4 by " << multiplier << " gives: " << multiply(4) << endl;

    // Using Lambda as a Function Parameter
    auto applyFunction = [](int x, auto func) { return func(x); };
    cout << "Applying square function on 8 gives: " << applyFunction(8, square) << endl;

    return 0;
}
