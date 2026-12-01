# Day 9 – Miles to Kilometers

## 📌 Challenge Overview

**Challenge:** Miles to Kilometers  
**Platform:** freeCodeCamp Daily Coding Challenges  
**Date:** December 1, 2026  
**Language:** Python  
**Status:** Completed ✅

Today's challenge focuses on converting a distance from miles into kilometers using a mathematical conversion formula.

The objective is to create a Python function that accepts a distance in miles and returns its equivalent distance in kilometers.

## 🎯 Problem Requirements

Implement a function called `convert_to_km(miles)` that:

1. Accepts a non-negative number representing distance in miles.
2. Converts the distance into kilometers.
3. Rounds the result to two decimal places.
4. Removes unnecessary trailing zeros from the rounded result.

### Conversion Formula

**1 mile = 1.60934 kilometers**

\[
\text{Kilometers} = \text{Miles} \times 1.60934
\]

## 💡 Examples

### Example 1

**Input:**

```python
convert_to_km(1)
```

**Output:**

```python
1.61
```

**Explanation:**

1 × 1.60934 = 1.60934

Rounded to two decimal places: 1.61.

### Example 2

**Input:**

```python
convert_to_km(21)
```

**Output:**

```python
33.8
```

**Explanation:**

21 × 1.60934 = 33.79614

Rounded to two decimal places: 33.8.

### Example 3

**Input:**

```python
convert_to_km(3.5)
```

**Output:**

```python
5.63
```

**Explanation:**

3.5 × 1.60934 = 5.63269

Rounded to two decimal places: 5.63.

## 🧠 Step-by-Step Solution Approach

### Step 1 – Create the Function

Define a function named `convert_to_km()` that accepts miles as its parameter.

```python
def convert_to_km(miles):
```

### Step 2 – Apply the Conversion Formula

Multiply the given distance by `1.60934`.

```python
km = miles * 1.60934
```

### Step 3 – Round the Result

Use Python's built-in `round()` function to round the result to two decimal places.

```python
return round(km, 2)
```

The second argument, `2`, specifies the number of decimal places.

### Step 4 – Return the Result

Return the rounded kilometer value.

Python returns a numeric value, so unnecessary trailing zeros are not preserved as part of a fixed-width decimal representation.

## 🧪 Test Cases

| Test | Input | Expected Output |
|---|---:|---:|
| 1 | `1` | `1.61` |
| 2 | `21` | `33.8` |
| 3 | `3.5` | `5.63` |
| 4 | `0` | `0` |
| 5 | `0.621371` | `1` |

**Result:** All five official freeCodeCamp test cases passed. ✅

## 📚 Python Concepts Practised

- Python Functions
- Function Parameters
- Return Statements
- Mathematical Operations
- Multiplication
- Floating-Point Numbers
- `round()` – Rounding numerical values
- Applying Mathematical Formulas

## ⏱️ Complexity Analysis

**Time Complexity: O(1)**

The function performs a fixed number of arithmetic operations and rounding operations, regardless of the input value.

**Auxiliary Space Complexity: O(1)**

Only a fixed number of variables are used. No additional data structures are required.

## 💡 What I Learned

This challenge helped me reinforce my understanding of basic mathematical operations in Python.

My key takeaways:

1. How to apply mathematical conversion formulas in Python.
2. How to work with floating-point numbers.
3. How to use the built-in `round()` function.
4. How to control decimal precision.
5. How to write simple and readable Python functions.

Today's challenge was relatively straightforward compared to some previous challenges, but it was a useful opportunity to strengthen my Python fundamentals.

## 🚀 Learning Journey

**Day 9 completed!**

Every coding challenge gives me another opportunity to practice Python, strengthen my fundamentals, and improve my problem-solving skills.

Nine challenges completed. More learning ahead!

---

**Repository:** freeCodeCamp Daily Coding Challenges  
**Language:** Python 🐍

**Keep Learning. Keep Building. Keep Growing.**