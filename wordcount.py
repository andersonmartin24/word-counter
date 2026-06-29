"""
wordcount.py — Word count CLI tool

Usage:
    python wordcount.py <file>

Prints the total word count and the top 5 most common words in a text file.
"""

import sys
import re
from collections import Counter


def count_words(text):
    words = re.findall(r"[a-z']+", text.lower())
    return words


def main():
    if len(sys.argv) != 2:
        print("Usage: python wordcount.py <file>")
        sys.exit(1)

    filepath = sys.argv[1]

    try:
        with open(filepath, "r", encoding="utf-8") as f:
            text = f.read()
    except FileNotFoundError:
        print(f"Error: file '{filepath}' not found.")
        sys.exit(1)

    words = count_words(text)
    total = len(words)
    top5 = Counter(words).most_common(5)

    print(f"Word count: {total}")
    print(f"Top 5 words:")
    for word, count in top5:
        print(f"  {word}: {count}")


if __name__ == "__main__":
    main()
