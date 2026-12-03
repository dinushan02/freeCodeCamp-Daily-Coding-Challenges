# Day 10 – Camel to Snake

## 📌 Challenge Overview

**Challenge:** Camel to Snake  
**Platform:** freeCodeCamp Daily Coding Challenges  
**Date:** December 2, 2026  
**Language:** Python  
**Status:** Completed ✅

Today's challenge focuses on Python string manipulation and converting camelCase naming conventions into snake_case.

The objective is to create a Python function that converts a given camelCase string into snake_case by identifying uppercase characters and separating words with underscores.

## 🎯 Problem Requirements

Implement a function called `to_snake(text)` that:

1. Accepts a string written in camelCase.
2. Identifies every uppercase letter.
3. Converts all letters into lowercase.
4. Adds an underscore (`_`) before every uppercase letter.
5. Returns the final snake_case string.

### Naming Convention Examples

| camelCase | snake_case |
|---|---|
| `helloWorld` | `hello_world` |
| `myVariableName` | `my_variable_name` |
| `freecodecampDailyChallenges` | `freecodecamp_daily_challenges` |

## 💡 Examples

### Example 1

**Input:**

```python
to_snake("helloWorld")
```

**Output:**

```python
"hello_world"
```

### Example 2

**Input:**

```python
to_snake("myVariableName")
```

**Output:**

```python
"my_variable_name"
```

### Example 3

**Input:**

```python
to_snake("freecodecampDailyChallenges")
```

**Output:**

```python
"freecodecamp_daily_challenges"
```

## 🧠 Step-by-Step Solution Approach

### Step 1 – Create the Function

Define a function named `to_snake()` that accepts a string as its parameter.

```python
def to_snake(text):
```

### Step 2 – Initialize an Empty String

Create an empty string to store the converted result.

```python
result = ""
```

### Step 3 – Iterate Through Each Character

Use a `for` loop to process every character in the input string.

```python
for char in text:
```

### Step 4 – Detect Uppercase Characters

Use the built-in `isupper()` method to check whether the current character is uppercase.

```python
if char.isupper():
```

### Step 5 – Convert Uppercase Characters

Convert the uppercase character into lowercase using `lower()`.

```python
char = char.lower()
```

Add an underscore before the lowercase character.

```python
result += "_"
```

### Step 6 – Build the Final String

Add the processed character to the result.

```python
result += char
```

For characters that are already lowercase, simply add them without inserting an underscore.

### Step 7 – Return the Result

Return the completed snake_case string.

```python
return result
```

## 🧪 Test Cases

| Test | Input | Expected Output |
|---|---|---|
| 1 | `helloWorld` | `hello_world` |
| 2 | `myVariableName` | `my_variable_name` |
| 3 | `freecodecampDailyChallenges` | `freecodecamp_daily_challenges` |

**Result:** All three official freeCodeCamp test cases passed. ✅

## 📚 Python Concepts Practised

- String Manipulation
- String Iteration
- `for` Loops
- `isupper()` – Detecting uppercase characters
- `lower()` – Converting characters into lowercase
- String Concatenation using `+=`
- Conditional Statements (`if`)
- Functions and Return Statements
- Naming Conventions: camelCase and snake_case

## ⏱️ Complexity Analysis

Let `n` represent the number of characters in the input string.

**Time Complexity: O(n)**

The function processes every character exactly once. Each character requires a constant amount of checking and processing.

**Auxiliary Space Complexity: O(n)**

The resulting string requires additional space proportional to the length of the input.

## 💡 What I Learned

This challenge helped me improve my understanding of Python string manipulation.

My key takeaways:

1. How to identify uppercase characters using `isupper()`.
2. How to convert characters into lowercase using `lower()`.
3. How to build strings using concatenation.
4. How to process strings character by character.
5. How to convert camelCase naming into snake_case.
6. Why the order of operations matters when modifying a result.

One important lesson from this challenge is that small logical mistakes can produce unexpected outputs. Understanding the correct order of operations helped me fix my initial implementation.

## 🚀 Learning Journey

**Day 10 completed!**

Every coding challenge is helping me strengthen my Python fundamentals, improve my logical thinking, and become more confident in solving programming problems.

10 challenges completed. More learning ahead!

---

**Repository:** freeCodeCamp Daily Coding Challenges  
**Language:** Python 🐍

**Keep Learning. Keep Building. Keep Growing.**