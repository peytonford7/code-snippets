# ----------------------------
# Functions
# ----------------------------

# Define a simple function to add two numbers
def add_numbers(num1, num2):
    return num1 + num2

# Call the function
total = add_numbers(2, 3)
print("Adding 2 + 3 =", total)

# Define another function to subtract numbers
def subtract_numbers(num1, num2):
    return num1 - num2

result = subtract_numbers(10, 4)
print("Subtracting 10 - 4 =", result)

# Function with default parameter
def greet(name="Guest"):
    print(f"Hello, {name}!")

greet("Peyton")
greet()
