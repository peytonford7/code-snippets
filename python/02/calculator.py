# ----------------------------
# Simple Calculator
# ----------------------------

# Ask the user for two numbers
print("Welcome to the Simple Calculator!")
num1 = input("Enter the first number: ")
num2 = input("Enter the second number: ")

# Convert the input strings into numbers
try:
    num1 = float(num1)
    num2 = float(num2)
except ValueError:
    print("Error: Please enter valid numbers next time.")
    exit()

# Ask which operation to perform
print("\nChoose an operation:")
print("1. Add (+)")
print("2. Subtract (-)")
print("3. Multiply (*)")
print("4. Divide (/)")
choice = input("Enter your choice (1-4): ")

# Perform the operation
print("\nCalculating result...")

if choice == "1":
    result = num1 + num2
    print(f"The sum of {num1} and {num2} is: {result}")

elif choice == "2":
    result = num1 - num2
    print(f"The difference between {num1} and {num2} is: {result}")

elif choice == "3":
    result = num1 * num2
    print(f"The product of {num1} and {num2} is: {result}")

elif choice == "4":
    if num2 == 0:
        print("Error: Cannot divide by zero.")
    else:
        result = num1 / num2
        print(f"The result of dividing {num1} by {num2} is: {result}")

else:
    print("Invalid choice! Please choose 1–4.")