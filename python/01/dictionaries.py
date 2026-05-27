# ----------------------------
# Dictionaries
# ----------------------------

# Create dictionaries
store = {
    "apples": 10,
    "bananas": 5
}

store2 = dict(oranges=12, grapes=8)

print("Store 1:", store)
print("Store 2:", store2)
print("Type of store:", type(store))
print("Number of items in store:", len(store))

# Access items
print("Number of apples:", store["apples"])
print("Number of bananas:", store.get("bananas"))

# Keys, values, items
print("Keys in store:", store.keys())
print("Values in store:", store.values())
print("Items in store:", store.items())

# Check if a key exists
print("Is 'apples' in store?", "apples" in store)
print("Is 'mango' in store?", "mango" in store)

# Change values
store["apples"] = 15
store.update({"pears": 7})
print("After updating apples and adding pears:", store)

# Remove items
print("Removed pears:", store.pop("pears"))
print("Store now:", store)

store["cherries"] = 20
print("After adding cherries:", store)

print("Removed last item:", store.popitem())
print("Store now:", store)

# Delete and clear
store["kiwi"] = 9
del store["kiwi"]
print("Store after deleting kiwi:", store)

store2.clear()
print("Store 2 after clearing:", store2)

# Copying dictionaries
store2 = store.copy()
store2["watermelon"] = 3
print("Original store:", store)
print("Copied store:", store2)

# Nested dictionaries
fruit1 = {"name": "apple", "stock": 10}
fruit2 = {"name": "banana", "stock": 5}

inventory = {
    "fruit1": fruit1,
    "fruit2": fruit2
}

print("Inventory:", inventory)
print("Name of fruit1:", inventory["fruit1"]["name"])
