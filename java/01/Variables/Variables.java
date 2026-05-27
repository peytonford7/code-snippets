// ----------------------------
// Variables and Data Types
// ----------------------------

public class Variables {

    public static void main(String[] args) {

        // Variables and Data Types
        int a = 10, b = 3;
        char letter = 'A';
        boolean thisIsCode = true;

        System.out.println("a = " + a + ", b = " + b);
        System.out.println("letter = " + letter + ", this is code = " + thisIsCode);

        // Arithmetic Operators
        System.out.println("a + b = " + (a + b));
        System.out.println("a - b = " + (a - b));
        System.out.println("a * b = " + (a * b));
        System.out.println("a / b = " + (a / b));
        System.out.println("a % b = " + (a % b) + "\n");

        // Relational and Logical Operators
        System.out.println("a > b : " + (a > b));
        System.out.println("a < b : " + (a < b));
        System.out.println("a == b : " + (a == b));
        System.out.println("Max of a and b = " + ((a > b) ? a : b) + "\n");

        // Assignment, Increment, Ternary
        int x = 5;
        System.out.println("x = " + x);
        x += 2;
        System.out.println("x += 2 =" + x);
        x++;
        System.out.println("x++ = " + x);
    }
}