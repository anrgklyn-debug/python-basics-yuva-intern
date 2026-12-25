import string

def analyse_sentence(sentence):
    words = []
    for word in sentence.lower().split():
        word = word.strip(string.punctuation)
        if word:
            words.append(word)

    counts = {}
    for word in words:
        counts[word] = counts.get(word, 0) + 1

    longest = max(words, key=len) if words else ""
    return len(words), longest, counts

sentence = input("Enter a sentence: ")
total, longest, counts = analyse_sentence(sentence)

print("Number of words:", total)
print("Longest word:", longest)
print("Word frequency:")
for word, count in counts.items():
    print(f"  {word}: {count}")
