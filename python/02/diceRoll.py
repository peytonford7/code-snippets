# ----------------------------
# Dice Roll
# ----------------------------

# This program simulates rolling a six-sided dice.
# The user can roll as many times as they want.

import random  # Import random for dice rolling

print("Welcome to the Dice Roller Simulator!")

while True:
    # Ask if the user wants to roll the dice
    roll = input("\nType 'roll' to roll the dice or 'quit' to stop: ").lower()

    if roll == "quit":
        print("Goodbye! Thanks for playing!")
        break
    elif roll == "roll":
        # Generate a random number between 1 and 6
        dice_value = random.randint(1, 6)
        print(f"You rolled a {dice_value}!")
    else:
        print("Invalid choice! Type 'roll' or 'quit'.")