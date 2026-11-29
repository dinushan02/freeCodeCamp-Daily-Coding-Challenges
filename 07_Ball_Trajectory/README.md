# Day 7 – Ball Trajectory

## 📌 Challenge Overview

**Challenge:** Ball Trajectory  
**Platform:** freeCodeCamp Daily Coding Challenges  
**Language:** Python  
**Status:** Completed ✅

Today's challenge is inspired by the classic Pong video game, released on November 29, 1972.

The task is to determine the next position of a ball moving inside a 2D matrix.

The matrix contains:
- `1` – Previous position of the ball.
- `2` – Current position of the ball.
- `0` – Empty position.

The ball continues moving in a straight line based on its previous movement direction. When it reaches a matrix boundary, it bounces by reversing its direction.

## 🎯 Problem Requirements

Implement a function called `get_next_location(matrix)` that:

1. Finds the previous and current positions of the ball.
2. Determines the movement direction.
3. Calculates the predicted next position.
4. Checks whether the ball hits a matrix boundary.
5. Reverses the appropriate direction when a collision occurs.
6. Returns the next position as `[row, column]`.

### Wall Collision Rules

| Collision | Required action |
|---|---|
| Top wall | Reverse vertical direction |
| Bottom wall | Reverse vertical direction |
| Left wall | Reverse horizontal direction |
| Right wall | Reverse horizontal direction |
| Corner | Reverse both directions |

## 💡 Examples

### Example 1 – Normal Movement

**Input:**

```python
[
    [0, 0, 0, 0],
    [0, 0, 0, 0],
    [0, 1, 2, 0],
    [0, 0, 0, 0]
]
```

**Output:**

```python
[2, 3]
```

**Explanation:**

The ball moves one position to the right.

### Example 2 – Diagonal Movement

**Input:**

```python
[
    [0, 0, 0, 0],
    [0, 0, 1, 0],
    [0, 2, 0, 0],
    [0, 0, 0, 0]
]
```

**Output:**

```python
[3, 0]
```

**Explanation:**

The ball moves diagonally down and left.

### Example 3 – Top Wall Collision

**Input:**

```python
[
    [0, 2, 0, 0],
    [1, 0, 0, 0],
    [0, 0, 0, 0],
    [0, 0, 0, 0]
]
```

**Output:**

```python
[1, 2]
```

**Explanation:**

The ball reaches the top boundary. Its vertical direction reverses.

### Example 4 – Left Wall Collision

**Input:**

```python
[
    [0, 0, 0, 0],
    [0, 0, 0, 0],
    [2, 0, 0, 0],
    [0, 1, 0, 0]
]
```

**Output:**

```python
[1, 1]
```

**Explanation:**

The ball reaches the left boundary. Its horizontal direction reverses.

### Example 5 – Corner Collision

**Input:**

```python
[
    [0, 0, 0, 0],
    [0, 0, 0, 0],
    [0, 0, 1, 0],
    [0, 0, 0, 2]
]
```

**Output:**

```python
[2, 2]
```

**Explanation:**

The ball reaches the bottom-right corner. Both vertical and horizontal directions reverse.

## 🧠 Step-by-Step Solution Approach

### Step 1 – Find the Ball Positions

Use nested loops and `enumerate()` to traverse the matrix.

- When the value is `1`, store its row and column indexes in `previous`.
- When the value is `2`, store its row and column indexes in `current`.

```python
previous = []
current = []

for row_index, row in enumerate(matrix):
    for column_index, value in enumerate(row):

        if value == 1:
            previous = [row_index, column_index]

        elif value == 2:
            current = [row_index, column_index]
```

### Step 2 – Calculate Movement Direction

Calculate the difference between the current and previous positions.

```python
row_direction = current[0] - previous[0]
column_direction = current[1] - previous[1]
```

The differences determine how the ball moves:

- Positive row direction: Moving down.
- Negative row direction: Moving up.
- Positive column direction: Moving right.
- Negative column direction: Moving left.
- Zero: No movement along that axis.

### Step 3 – Calculate the Next Position

Add the movement direction to the current position.

```python
next_row = current[0] + row_direction
next_column = current[1] + column_direction
```

### Step 4 – Handle Horizontal Wall Collisions

Check whether the predicted column is outside the valid matrix boundaries.

```python
if next_column < 0 or next_column >= len(matrix[0]):
    column_direction *= -1
    next_column = current[1] + column_direction
```

If the ball reaches the left or right boundary, reverse its horizontal direction.

### Step 5 – Handle Vertical Wall Collisions

Check whether the predicted row is outside the valid matrix boundaries.

```python
if next_row < 0 or next_row >= len(matrix):
    row_direction *= -1
    next_row = current[0] + row_direction
```

If the ball reaches the top or bottom boundary, reverse its vertical direction.

Two independent `if` statements allow both directions to reverse when the ball hits a corner.

### Step 6 – Return the Result

```python
return [next_row, next_column]
```

Return the next position as a list containing the row and column indexes.

## 🧪 Test Cases

| Test | Expected Output |
|---|---|
| Test 1 | `[2, 3]` |
| Test 2 | `[3, 0]` |
| Test 3 | `[1, 2]` |
| Test 4 | `[1, 1]` |
| Test 5 | `[2, 2]` |

**Result:** All official challenge test cases passed. ✅

## 📚 Python Concepts Practised

- 2D Lists (Matrices)
- Nested `for` loops
- `enumerate()`
- List indexing
- Coordinate calculations
- Variables and arithmetic operations
- Conditional statements (`if`)
- Boundary checking
- Direction reversal
- Functions and return statements

## ⏱️ Complexity Analysis

Let:
- `R` = Number of rows.
- `C` = Number of columns.

**Time Complexity: O(R × C)**

The nested loops traverse every element in the matrix to find the two ball positions. The remaining calculations take constant time.

**Auxiliary Space Complexity: O(1)**

Only a fixed number of variables and position lists are used, regardless of the matrix size.

## 💡 What I Learned

This challenge helped me understand how to work with 2D matrices and coordinate-based movement.

My key takeaways:

1. How to find specific elements and their positions in a matrix.
2. How to calculate movement direction using coordinate differences.
3. How to handle matrix boundaries.
4. How to reverse movement directions when a collision occurs.
5. Why independent conditions are important when handling corner collisions.

Most importantly, I learned how to break a problem involving multiple conditions into smaller, manageable steps.

## 🚀 Learning Journey

**Day 7 completed!**

Every coding challenge gives me an opportunity to strengthen my Python fundamentals, improve my logical thinking, and become a better problem solver.

One problem at a time. One concept at a time. Continuous improvement.

---

**Repository:** [freeCodeCamp Daily Coding Challenges](https://github.com/)

**Language:** Python 🐍

**Keep Learning. Keep Building. Keep Growing.**