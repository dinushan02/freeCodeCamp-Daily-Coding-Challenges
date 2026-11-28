"""
Word Guesser

Compare a secret word with a guess and return:
- "2" for a correct letter in the correct position.
- "1" for a correct letter in the wrong position.
- "0" if the letter does not match.

Each letter in the secret word can only be used once.
"""


def compare(word, guess):
    result = ["0"] * len(word)
    used = [False] * len(word)

    # Pass 1: Identify exact matches
    for index in range(len(word)):
        if word[index] == guess[index]:
            result[index] = "2"
            used[index] = True

    # Pass 2: Count remaining secret letters
    frequency = {}

    for index, char in enumerate(word):
        if used[index]:
            continue

        frequency[char] = frequency.get(char, 0) + 1

    # Pass 3: Identify partial matches
    for index, char in enumerate(guess):
        if result[index] == "2":
            continue

        if char in frequency and frequency[char] > 0:
            result[index] = "1"
            frequency[char] -= 1

    return "".join(result)


if __name__ == "__main__":
    print(compare("APPLE", "POPPA"))
    print(compare("REACT", "TRACE"))
    print(compare("DEBUGS", "PYTHON"))
    print(compare("JAVASCRIPT", "TYPESCRIPT"))
    print(compare("ORANGE", "ROUNDS"))
    print(compare("WIRELESS", "ETHERNET"))