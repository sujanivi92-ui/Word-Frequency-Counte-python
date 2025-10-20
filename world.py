# Word Frequency Counter

# Step 1: Get input from user
sentence = input("Enter a sentence: ")

# Step 2: Split sentence into words
words = sentence.split()

# Step 3: Create dictionary to count frequency
frequency = {}

for word in words:
    word = word.lower()  # make it case-insensitive
    frequency[word] = frequency.get(word, 0) + 1

# Step 4: Display results neatly
print("\nWord Frequency Count:")
count = 1
for word, freq in frequency.items():
    print(f"{count}. {word} -> {freq}")
    count += 1
