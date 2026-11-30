"""
Problem:
    AI Detector

Description:
    Determine whether a given text is likely AI-generated based
    on three specific conditions.

Detection Rules:
    1. Two or more dashes (-).
    2. Two or more sets of parentheses.
    3. Three or more words containing at least seven letters.

    If any one of these conditions is satisfied, return "AI".
    Otherwise, return "Human".

Expected Interaction:

    Input:
        "The quick brown fox jumped over the lazy dog."

    Output:
        "Human"

    Input:
        "Yes - you're right! I made a mistake there - let me try again."

    Output:
        "AI"
"""


def detect_ai(text):
    words = text.split(" ")

    # Rule 1: Check for two or more dashes.
    if text.count("-") >= 2:
        return "AI"

    # Rule 2: Check for two or more sets of parentheses.
    if text.count("(") >= 2:
        return "AI"

    # Rule 3: Count words containing at least seven letters.
    long_words = 0

    for word in words:
        cleaned_word = ""

        for char in word:
            if char.isalpha():
                cleaned_word += char

        if len(cleaned_word) >= 7:
            long_words += 1

    if long_words >= 3:
        return "AI"

    return "Human"


# Test cases
print(detect_ai("The quick brown fox jumped over the lazy dog."))
print(detect_ai("The hypersonic brown fox - jumped (over) the lazy dog."))
print(detect_ai("Yes - you're right! I made a mistake there - let me try again."))
print(detect_ai("The extraordinary students were studying vivaciously."))
print(detect_ai("The (excited) student was (coding) in the library."))