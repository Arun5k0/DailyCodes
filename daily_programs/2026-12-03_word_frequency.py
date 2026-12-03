"""Count how often each word appears in a sentence.

Example:
    Enter a sentence: Python is fun and Python is easy
    Word counts:
    python: 2
    is: 2
    fun: 1
    and: 1
    easy: 1
"""

import re


def count_words(sentence):
    """Return a dictionary containing each word and its frequency."""
    words = re.findall(r"\b[\w']+\b", sentence.lower())
    counts = {}

    for word in words:
        # Add one to the word's existing count, or start at zero.
        counts[word] = counts.get(word, 0) + 1

    return counts


def main():
    sentence = input("Enter a sentence: ").strip()

    if not sentence:
        print("Please enter a sentence.")
        return

    word_counts = count_words(sentence)

    print("Word counts:")
    for word, count in word_counts.items():
        print(f"{word}: {count}")


if __name__ == "__main__":
    main()
