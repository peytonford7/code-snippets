# ----------------------------
# Rock, Paper, Scissors Game
# ----------------------------

import random  # For the computer's random choice

print("Welcome to Rock, Paper, Scissors!")

options = ["rock", "paper", "scissors"]

while True:
    # Get user choice
    player_choice = input("\nType rock, paper, or scissors (or 'quit' to stop): ").lower()

    # Allow the user to quit
    if player_choice == "quit":
        print("Thanks for playing! Goodbye!")
        break

    # Check if input is valid
    if player_choice not in options:
        print("Invalid choice! Please type rock, paper, or scissors.")
        continue

    # Computer randomly chooses
    computer_choice = random.choice(options)

    print(f"You chose: {player_choice}")
    print(f"Computer chose: {computer_choice}")

    # Decide the winner
    if player_choice == computer_choice:
        print("It's a tie!")
    elif (player_choice == "rock" and computer_choice == "scissors") or \
         (player_choice == "paper" and computer_choice == "rock") or \
         (player_choice == "scissors" and computer_choice == "paper"):
        print("You win!")
    else:
        print("Computer wins!")
