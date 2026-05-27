# ----------------------------
# Word Counter
# ----------------------------

# This program counts how many times each word appears in a sentence.

print("Welcome to the Word Counter!")

# Ask the user to type a sentence
sentence = input("Enter a sentence: ")

# Convert the sentence into lowercase to make counting consistent
sentence = sentence.lower()

# Split the sentence into individual words
words = sentence.split()

# Create an empty dictionary to store word counts
word_count = {}

# Loop through each word in the list
for word in words:
    # If the word is already in the dictionary, add 1 to its count
    if word in word_count:
        word_count[word] += 1
    # If not, add it to the dictionary with a count of 1
    else:
        word_count[word] = 1

# Display the results
print("\nWord Counts:")
for word, count in word_count.items():
    print(f"{word}: {count}")

print("\nThanks for using the Word Counter!")
