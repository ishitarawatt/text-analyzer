import re
import string
from collections import Counter

with open("input.txt", encoding="utf-8") as f:
    text = f.read()

# Clean text
clean_text = text.lower().translate(str.maketrans("", "", string.punctuation))
words = clean_text.split()

# Word count
word_count = len(words)

# Top 5 frequent words
common_words = Counter(words).most_common(5)

# Sentence count
# A sentence ends at . ! or ? followed by a space or the end, so "3.5" stays whole
sentences = re.split(r"[.!?]+(?:\s|$)", text)
sentence_lengths = [len(s.split()) for s in sentences if s.strip()]

# Save result
with open("analysis.txt", "w", encoding="utf-8") as f:
    f.write(f"Total Words: {word_count}\n")
    f.write("Top 5 Words:\n")
    for word, count in common_words:
        f.write(f"{word}: {count}\n")
    f.write(f"Sentence Lengths: {sentence_lengths}\n")

print(" Text analysis completed & saved to analysis.txt")
