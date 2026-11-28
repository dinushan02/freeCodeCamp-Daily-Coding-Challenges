# Word Guesser – Python Solution

## 📌 Challenge Overview

**Challenge:** Word Guesser  
**Platform:** freeCodeCamp Daily Coding Challenge  
**Programming Language:** Python  
**Status:** Completed ✅

The objective of this challenge is to compare a secret word with a guessed word and determine how accurately each guessed letter matches the secret word.

The solution returns a string containing `0`, `1`, and `2` based on the matching rules.

## 📝 Problem Description

Given two strings of the same length, a secret word and a guess, compare the guess to the secret word using the following rules:

- `"2"` if the letter is in the secret word and in the correct position.
- `"1"` if the letter is in the secret word but in the wrong position.
- `"0"` if the letter is not in the secret word.

### Important Rules

- Both strings contain only uppercase letters (`A` to `Z`).
- Each letter in the secret word can be used at most once.
- Exact matches (`"2"`) must be assigned first.
- Partial matches (`"1"`) must be assigned from left to right.
- Duplicate letters must be handled correctly.

## 💡 Examples

### Example 1

**Input:**

```python
compare("APPLE", "POPPA")
```

**Output:**

```python
"10201"
```

Explanation:

- First P: Correct letter, wrong position → `1`
- O: Not present in the secret word → `0`
- Second P: Correct letter, correct position → `2`
- Third P: No unused P remains → `0`
- A: Correct letter, wrong position → `1`

### Example 2

**Input:**

```python
compare("REACT", "TRACE")
```

**Output:**

```python
"11221"
```

### Example 3

**Input:**

```python
compare("DEBUGS", "PYTHON")
```

**Output:**

```python
"000000"
```

## 🧠 Problem-Solving Approach

I initially approached this problem using nested loops to identify exact and partial matches.

After reviewing the solution, I improved the approach using a dictionary to track the frequency of unused characters.

The final solution uses three passes.

### Pass 1: Identify Exact Matches

- Create a result list filled with `"0"`.
- Create a `used` list to track secret characters that have already been matched.
- Compare characters at the same positions.
- If they match, assign `"2"` and mark the secret position as used.

### Pass 2: Build a Frequency Dictionary

- Create an empty dictionary called `frequency`.
- Iterate through the secret word.
- Skip positions that have already been used.
- Count the remaining occurrences of each character using `dict.get()`.

Example:

```python
word = "APPLE"

frequency = {
    "A": 1,
    "P": 2,
    "L": 1,
    "E": 1
}
```

The dictionary stores how many occurrences of each character are available.

### Pass 3: Identify Partial Matches

- Iterate through the guess from left to right.
- Skip positions that already have an exact match.
- Check whether the guessed character exists in the frequency dictionary.
- If its frequency is greater than zero, assign `"1"`.
- Decrease its frequency by one.
- Otherwise, keep the result as `"0"`.

Finally, use `"".join(result)` to return the result as a string.

## 🐍 Python Concepts Used

- Functions
- Strings
- Lists
- Dictionaries
- Dictionary frequency counting
- `enumerate()`
- `range()`
- `dict.get()`
- Conditional statements (`if`)
- `continue`
- String indexing
- List indexing and updating
- Boolean values
- String `join()` method

## ⏱️ Complexity Analysis

Let `n` represent the length of the input strings.

### Time Complexity: O(n)

The solution performs three passes through the input:

1. Exact matching: O(n)
2. Frequency dictionary creation: O(n)
3. Partial matching: O(n)

Dictionary lookup and updates take O(1) average time.

Therefore:

**Total Time Complexity: O(n)**

### Auxiliary Space Complexity: O(n)

The solution uses:

- `result` list: O(n)
- `used` list: O(n)
- `frequency` dictionary: O(n)

Therefore:

**Auxiliary Space Complexity: O(n)**

## 🧪 Testing

All six official freeCodeCamp test cases passed successfully.

| Test | Secret | Guess | Expected Output | Status |
|---|---|---|---|---|
| 1 | `APPLE` | `POPPA` | `10201` | ✅ Passed |
| 2 | `REACT` | `TRACE` | `11221` | ✅ Passed |
| 3 | `DEBUGS` | `PYTHON` | `000000` | ✅ Passed |
| 4 | `JAVASCRIPT` | `TYPESCRIPT` | `0000222222` | ✅ Passed |
| 5 | `ORANGE` | `ROUNDS` | `110200` | ✅ Passed |
| 6 | `WIRELESS` | `ETHERNET` | `10021000` | ✅ Passed |

**Result: All test cases passed — 100% complete!**

## 📚 What I Learned

This challenge helped me understand how to handle duplicate characters when comparing strings.

I initially solved the problem using nested loops, but then improved the approach using a frequency dictionary.

Through this process, I practiced:

- Two-pass and multi-pass algorithms.
- Tracking used characters.
- Dictionary-based frequency counting.
- Preventing duplicate character matches.
- Improving time complexity from O(n²) to O(n).

Most importantly, I learned that solving a problem is only one part of programming. Finding a more efficient solution is equally important.

## 🔗 Challenge Source

[freeCodeCamp – Daily Coding Challenge](https://www.freecodecamp.org/learn/daily-coding-challenge/)

---

Part of my Python problem-solving journey through freeCodeCamp Daily Coding Challenges.

**Repository:** `freeCodeCamp-Daily-Coding-Challenges`