# ----------------------------
# Tip Calculator
# ----------------------------

# Greet the user
print("Welcome to the Tip Calculator!")

# Ask the user for the total bill amount
bill_input = input("Enter your total bill amount: ")

# Ask for the tip percentage
tip_input = input("Enter the tip percentage you'd like to leave (e.g., 15 for 15%): ")

# Try converting both inputs to numbers
try:
    bill = float(bill_input)
    tip_percent = float(tip_input)
except ValueError:
    print("Error: Please enter valid numbers for the bill and tip percentage.")
    exit()

# Calculate the tip and total
tip_amount = bill * (tip_percent / 100)
total = bill + tip_amount

# Display results
print("\nCalculating your total...")
print(f"Original bill: ${bill:.2f}")
print(f"Tip ({tip_percent}%): ${tip_amount:.2f}")
print(f"Total amount to pay: ${total:.2f}")

print("\nThank you for using the Tip Calculator! Enjoy your meal!")
