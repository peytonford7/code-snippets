# ----------------------------
# If Statements and User Input
# ----------------------------

# Ask the user for their age
age_input = input("Enter your age: ")

# Convert the input to an integer
age = int(age_input)

# Use if-elif-else to make decisions
if age < 13:
    print("You are a child.")
elif age < 20:
    print("You are a teenager.")
elif age < 65:
    print("You are an adult.")
else:
    print("You are a senior.")

print("\n--- Checking Even or Odd ---")

# Check if a number is even or odd
number = int(input("Enter a number: "))

if number % 2 == 0:
    print(f"{number} is even.")
else:
    print(f"{number} is odd.")
