# ----------------------------
# Loops & Conditional Logic
# ----------------------------

names = ["Dave", "Sara", "John"]

# Print each name using a for loop
for n in names:
    print("Name:", n)

print("\nLoop through a string:")
for ch in "Mississippi":
    print(ch)

# Skip a value with continue
print("\nSkipping Sara:")
for n in names:
    if n == "Sara":
        continue
    print(n)

# Simple ranges
print("\nNumbers 0 to 3:")
for x in range(4):
    print(x)

print("\nNumbers 2 to 3:")
for x in range(2, 4):
    print(x)

# Step through numbers
print("\nNumbers 0 to 15 stepping by 5:")
for x in range(0, 20, 5):
    print(x)
else:
    print("Ended Loop")

# Nested loops
actions = ["codes", "eats", "sleeps"]
people = ["Alice", "Bob"]

for person in people:
    for action in actions:
        print(f"{person} {action}")
