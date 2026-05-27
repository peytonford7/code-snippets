# ----------------------------
# Lists
# ----------------------------

# Create a list of users
users = ["Peyton", "Alex", "Jordan"]
print("Initial list of users:", users)

# Add a new user using +=
users += ["Chris"]
print("After adding Chris:", users)

# Add multiple users using extend
users.extend(["Sam", "Jamie"])
print("After adding Sam and Jamie:", users)

# Insert a user at a specific position
users.insert(1, "Morgan")
print("After inserting Morgan at index 1:", users)

# Insert without deleting existing items
users[2:2] = ["Riley", "Casey"]
print("After inserting Riley and Casey at index 2:", users)

# Replace values (insert with deletion)
users[1:3] = ["Dana", "Evan"]
print("After replacing two users:", users)

# Sort alphabetically
users.sort()
print("Users sorted alphabetically:", users)

# Remove by index
del users[1]
print("After deleting the user at index 1:", users)

# Copy the list
users_copy = users.copy()
print("Copy of users list:", users_copy)
