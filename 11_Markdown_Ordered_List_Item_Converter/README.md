# Day 11 – Markdown Ordered List Item Converter

## 📌 Challenge Information

- **Platform:** freeCodeCamp
- **Challenge:** Daily Coding Challenge
- **Day:** 11
- **Date:** December 3, 2026
- **Language:** Python
- **Status:** Completed ✅
- **Test Result:** 100% Complete

---

## 🎯 Problem Description

Given a string representing an ordered list item in Markdown, return the equivalent HTML string.

A valid ordered list item must:

1. Start with zero or more spaces.
2. Contain a number greater than or equal to 1.
3. Have a period (`.`) immediately after the number.
4. Have at least one space after the period.
5. Contain the list item text.

If the input does not follow the required format, return `"Invalid format"`.

Otherwise, wrap the list item text inside HTML `<li>` tags.

## 💡 Examples

| Input | Expected Output |
|---|---|
| `"1. My item"` | `"<li>My item</li>"` |
| `" 1.  Another item"` | `"<li>Another item</li>"` |
| `"1 . invalid item"` | `"Invalid format"` |
| `"2. list item text"` | `"<li>list item text</li>"` |
| `". invalid again"` | `"Invalid format"` |
| `"A. last invalid"` | `"Invalid format"` |

## 🧠 Solution Approach

The solution uses Python string methods and conditional statements to validate the input.

### Step 1: Remove leading spaces

Use `lstrip()` to remove spaces at the beginning of the input.

### Step 2: Split the input

Use `split(" ", 1)` to separate the number and the list item text at the first space.

### Step 3: Validate the format

Check whether two parts exist and whether the first part ends with a period.

### Step 4: Extract the number

Use string slicing to remove the period from the number.

### Step 5: Extract the list item text

Use `strip()` to remove unnecessary whitespace around the item text.

### Step 6: Validate the input

Check that:
- The item text is not empty.
- The number contains digits only.
- The number is greater than or equal to 1.

### Step 7: Generate HTML

If the input is valid, return the item text wrapped inside `<li>` tags.

Otherwise, return `"Invalid format"`.

## 🛠️ Python Concepts Practised

- Functions
- String methods: `lstrip()`, `split()`, `endswith()`, `strip()`, `isdigit()`
- String slicing
- Conditional statements (`if` / `else`)
- Type conversion using `int()`
- F-strings
- Input validation
- Edge case handling

## ⏱️ Time and Space Complexity

Let `n` represent the length of the input string.

- **Time Complexity:** O(n) – String processing and validation take linear time.
- **Auxiliary Space Complexity:** O(n) – Splitting and creating cleaned strings require additional space.

## 🧪 Testing

The solution was tested against the official freeCodeCamp challenge tests.

**Result: 100% Complete – All official tests passed.** ✅

Additional local test cases included:

- Valid ordered list item
- Leading spaces
- Missing space after the period
- Space before the period
- Zero as the list number
- Empty list item text
- Tab instead of a space

## 📚 What I Learned

This challenge helped me understand how to validate a structured string using Python.

I practiced extracting information from strings, checking conditions, handling invalid input, and generating HTML output.

The biggest lesson was that even a small function needs careful input validation and edge case handling.

## 🚀 Learning Journey

**11 Days Completed – One Challenge at a Time!**

I am continuing to improve my Python programming and problem-solving skills through the freeCodeCamp Daily Coding Challenges.

---

**GitHub Repository:**  
https://github.com/dinushan02/freeCodeCamp-Daily-Coding-Challenges