"""
Problem:
    Ball Trajectory

Description:
    Given a matrix containing the previous position (1) and current
    position (2) of a ball, calculate and return its next position.

    The ball moves in a straight line. When it reaches a matrix
    boundary, its direction reverses.

Rules:
    - Top or bottom wall: reverse vertical direction.
    - Left or right wall: reverse horizontal direction.
    - Corner: reverse both directions.

Expected Interaction:

    Example 1:
        Input:
            [[0, 0, 0, 0],
             [0, 0, 0, 0],
             [0, 1, 2, 0],
             [0, 0, 0, 0]]

        Output:
            [2, 3]

    Example 2:
        Input:
            [[0, 0, 0, 0],
             [0, 0, 1, 0],
             [0, 2, 0, 0],
             [0, 0, 0, 0]]

        Output:
            [3, 0]
"""


def get_next_location(matrix):
    previous = []
    current = []

    # Find the previous and current positions.
    for row_index, row in enumerate(matrix):
        for column_index, value in enumerate(row):

            if value == 1:
                previous = [row_index, column_index]

            elif value == 2:
                current = [row_index, column_index]

    # Calculate movement directions.
    row_direction = current[0] - previous[0]
    column_direction = current[1] - previous[1]

    # Calculate the predicted next position.
    next_row = current[0] + row_direction
    next_column = current[1] + column_direction

    # Check horizontal wall collision.
    if next_column < 0 or next_column >= len(matrix[0]):
        column_direction *= -1
        next_column = current[1] + column_direction

    # Check vertical wall collision.
    if next_row < 0 or next_row >= len(matrix):
        row_direction *= -1
        next_row = current[0] + row_direction

    return [next_row, next_column]


# Example usage
matrix = [
    [0, 0, 0, 0],
    [0, 0, 0, 0],
    [0, 1, 2, 0],
    [0, 0, 0, 0]
]

result = get_next_location(matrix)
print(result)