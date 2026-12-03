"""
Problem:
    Camel to Snake

Description:
    Convert a given camelCase string into snake_case.

Requirements:
    - The input contains only uppercase and lowercase letters.
    - The input always starts with a lowercase letter.
    - Every uppercase letter starts a new word.
    - Convert all letters into lowercase.
    - Separate words using an underscore (_).

Expected Interaction:

    Input:
        to_snake("helloWorld")

    Output:
        "hello_world"

    Input:
        to_snake("myVariableName")

    Output:
        "my_variable_name"
"""


def to_snake(text):
    result = ""

    for char in text:
        if char.isupper():
            char = char.lower()
            result += "_"

        result += char

    return result


# Test cases
print(to_snake("helloWorld"))
print(to_snake("myVariableName"))
print(to_snake("freecodecampDailyChallenges"))