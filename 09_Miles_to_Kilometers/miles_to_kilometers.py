"""
Problem:
    Miles to Kilometers

Description:
    Convert a given distance in miles into kilometers.

    1 mile equals 1.60934 kilometers.

Requirements:
    - The input is always a non-negative number.
    - Convert miles into kilometers.
    - Round the result to two decimal places.
    - Remove unnecessary trailing zeros.

Formula:
    Kilometers = Miles * 1.60934

Expected Interaction:

    Input:
        convert_to_km(1)

    Output:
        1.61

    Input:
        convert_to_km(21)

    Output:
        33.8
"""


def convert_to_km(miles):
    km = miles * 1.60934
    return round(km, 2)


# Test cases
print(convert_to_km(1))         # 1.61
print(convert_to_km(21))        # 33.8
print(convert_to_km(3.5))       # 5.63
print(convert_to_km(0))         # 0.0
print(convert_to_km(0.621371))  # 1.0