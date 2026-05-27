# ----------------------------
# XML Dictionaries in Python
# ----------------------------

import xmltodict

# Create a simple dictionary for store items
store = {
    "apples": 15,
    "bananas": 5,
    "cherries": 20
}

print("Original store dictionary:", store)

# Copy the store dictionary and modify values
store2 = store.copy()  
store2["apples"] = 12
store2["bananas"] = 8
store2["cherries"] = 25
store2["watermelon"] = 3 

print("Modified copy of store (store2):", store2)

# Create nested dictionaries to represent detailed inventory
fruit1 = {"name": "apple", "stock": 10}
fruit2 = {"name": "banana", "stock": 5}

inventory = {
    "fruit1": fruit1,
    "fruit2": fruit2
}

print("Inventory dictionary:", inventory)