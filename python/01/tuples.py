# ----------------------------
# Tuples
# ----------------------------

# Create tuples
mytuple = ("Peyton", 23, True)
anothertuple = (1, 4, 2, 8)

print("My tuple:", mytuple)
print("Another tuple:", anothertuple)

# Convert tuple to list to modify
newlist = list(mytuple)
newlist.append("Student")
newtuple = tuple(newlist)
print("Modified tuple:", newtuple)

# Tuple unpacking
(one, two, *rest) = anothertuple
print("First:", one)
print("Second:", two)
print("Rest:", rest)

(one, *middle, last) = anothertuple
print("First:", one)
print("Middle:", middle)
print("Last:", last)

# Count occurrences
print("Count of 2 in anothertuple:", anothertuple.count(2))
