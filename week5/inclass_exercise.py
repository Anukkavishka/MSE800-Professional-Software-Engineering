## Exercise for zipping comprehension and filtering and also indexing sort by names alphabatically
names = ["Mia", "Leo", "Ana", "Tui"]
scores = [72, 45, 80, 50]

# Zip names and scores together
pairs = list(zip(names, scores, strict = True))
print("Zipped pairs:", pairs)

# Filter pairs where score is greater than 50
filtered_pairs = list(filter(lambda x: x[1] >= 50, pairs))
print("Filtered pairs (score >= 50):", filtered_pairs)

ranked = sorted(filtered_pairs, key=lambda x: x[1], reverse=True)

# Enumerate the filtered pairs
for index, (name, score) in enumerate(ranked, start=1):
    print(f"{index} {name} : {score}")
# Sort the filtered pairs by names alphabetically
