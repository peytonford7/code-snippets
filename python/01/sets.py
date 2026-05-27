# ----------------------------
# Sets
# ----------------------------

# Create sets
basket = {"apple", "banana", "orange"}
basket2 = set(("apple", "banana", "orange"))

print("Basket 1:", basket)
print("Basket 2:", basket2)
print("Type of basket:", type(basket))
print("Number of items in basket:", len(basket))

# Duplicates not allowed
basket = {"apple", "apple", "banana"}
print("Basket after adding duplicates:", basket)

# Check membership
print("Is banana in basket?", "banana" in basket)

# Add items
basket.add("pear")
print("Basket after adding pear:", basket)

# Merge sets
basket.update({"kiwi", "grape"})
print("Basket after merging with another set:", basket)

# Union
a = {"apple", "banana"}
b = {"cherry", "banana"}
print("Union of a and b:", a.union(b))

# Intersection
a.intersection_update(b)
print("Intersection of a and b:", a)

# Symmetric difference
a = {"apple", "banana"}
b = {"banana", "cherry"}
a.symmetric_difference_update(b)
print("Symmetric difference of a and b:", a)
