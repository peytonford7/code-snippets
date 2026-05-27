# ----------------------------
# Number Guessing Game
# ----------------------------

import random  # Import the random module to generate random numbers

print("Welcome to the Number Guessing Game!")

# The computer picks a random number between 1 and 20
secret_number = random.randint(1, 20)
attempts = 0  # Keep track of how many guesses the player makes

# Ask the player to start guessing
print("I'm thinking of a number between 1 and 20...")

# Keep looping until the user guesses correctly
while True:
    guess_input = input("Take a guess: ")

    # Make sure the input is a number
    try:
        guess = int(guess_input)
    except ValueError:
        print("Please enter a valid number!")
        continue

    # Add one to the number of attempts each time they guess
    attempts += 1

    # Compare the guess to the secret number
    if guess < secret_number:
        print("Too low! Try a higher number.")
    elif guess > secret_number:
        print("Too high! Try a lower number.")
    else:
        print(f"🎉 Correct! You guessed the number {secret_number} in {attempts} attempts!")
        break

print("\nThanks for playing the Number Guessing Game!")
