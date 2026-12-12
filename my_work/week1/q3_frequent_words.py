words = input().lower().split()

counts = {}
for word in words:
    counts[word] = counts.get(word, 0) + 1

# Dictionaries keep insertion order, so this follows first appearance.
print([word for word, count in counts.items() if count > 5])
