"""
CP1404 Practical
Count word occurrences in a string
This example is in the lecture notes 3 different ways
"""

def main():
    """Count the occurrences of words in a string."""

    text = "this is a collection of words of nice words this is a fun thing it is"
    words = text.split()
    word_to_count = {}

    # Count word occurrences
    for word in words:
        frequency = word_to_count.get(word, 0)
        word_to_count[word] = frequency + 1

    # To find the length of the longest word for formatting
    max_length = max((len(word) for word in word_to_count))

    # Print results in sorted order, aligned nicely
    for word in sorted(word_to_count):
        print(f"{word:{max_length}} : {word_to_count[word]}")



main()
