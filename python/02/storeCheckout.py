# ----------------------------
# Simple Store Checkout
# ----------------------------

# This program simulates a small store checkout system.
# The user can "buy" items, and the program adds up the total.

print("Welcome to the Simple Store!")

# Store items and prices using a dictionary
store = {
    "apple": 1.00,
    "banana": 0.75,
    "bread": 2.50,
    "milk": 3.25,
    "eggs": 2.00
}

# Display the store menu
print("\nAvailable items:")
for item, price in store.items():
    print(f"- {item.capitalize():10} ${price:.2f}")

# Create an empty list to store what the user buys
cart = []

while True:
    choice = input("\nType an item to buy (or 'done' to checkout): ").lower()

    if choice == "done":
        break
    elif choice in store:
        cart.append(choice)
        print(f"Added {choice} to your cart.")
    else:
        print("That item isn't in the store. Try again!")

# Calculate the total cost
if cart:
    total = sum(store[item] for item in cart)
    print("\nYou bought:")
    for item in cart:
        print(f"- {item.capitalize()} (${store[item]:.2f})")
    print(f"\nTotal cost: ${total:.2f}")
else:
    print("\nYou didn't buy anything!")

print("\nThanks for shopping with us!")
