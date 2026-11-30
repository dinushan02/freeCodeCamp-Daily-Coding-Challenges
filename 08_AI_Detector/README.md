# Day 8 – AI Detector

## 📌 Challenge Overview

**Challenge:** AI Detector  
**Platform:** freeCodeCamp Daily Coding Challenges  
**Language:** Python  
**Status:** Completed ✅

This challenge is inspired by the release of ChatGPT on November 30, 2022.

The objective is to determine whether a given string is likely AI-generated or human-written based on three specific text patterns.

The function returns:

- `"AI"` if at least one detection rule is satisfied.
- `"Human"` if none of the detection rules are satisfied.

## 🎯 Problem Requirements

Implement a function called `detect_ai(text)` that checks the following conditions:

### Rule 1 – Dash Detection

The text contains two or more dashes (`-`).

### Rule 2 – Parentheses Detection

The text contains two or more sets of parentheses (`()`).

Text can be present inside the parentheses.

### Rule 3 – Long Word Detection

The text contains three or more words with at least seven letters each.

Additional requirements:

- Words are separated by a single space.
- Only alphabetic characters count as letters in a word.
- Punctuation and other non-letter characters must not be included in the word length.

If any one of the three rules is satisfied, return `"AI"`.

Otherwise, return `"Human"`.

## 💡 Examples

### Example 1 – Human

**Input:**

```python
detect_ai("The quick brown fox jumped over the lazy dog.")
```

**Output:**

```text
Human
```

**Explanation:**

The sentence does not satisfy any of the three detection rules.

### Example 2 – Human

**Input:**

```python
detect_ai("The hypersonic brown fox - jumped (over) the lazy dog.")
```

**Output:**

```text
Human
```

**Explanation:**

The sentence contains only one dash and one set of parentheses. It does not contain three words with at least seven letters.

### Example 3 – AI

**Input:**

```python
detect_ai("Yes - you're right! I made a mistake there - let me try again.")
```

**Output:**

```text
AI
```

**Explanation:**

The sentence contains two dashes, satisfying Rule 1.

### Example 4 – AI

**Input:**

```python
detect_ai("The extraordinary students were studying vivaciously.")
```

**Output:**

```text
AI
```

**Explanation:**

The sentence contains at least three words with seven or more letters:

- extraordinary
- students
- studying
- vivaciously

This satisfies Rule 3.

### Example 5 – AI

**Input:**

```python
detect_ai("The (excited) student was (coding) in the library.")
```

**Output:**

```text
AI
```

**Explanation:**

The sentence contains two sets of parentheses, satisfying Rule 2.

## 🧠 Step-by-Step Solution Approach

### Step 1 – Separate the Text into Words

Use `split()` to separate the sentence into individual words.

```python
words = text.split(" ")
```

### Step 2 – Check for Dashes

Use the string `count()` method to count the number of dashes.

```python
if text.count("-") >= 2:
    return "AI"
```

If there are two or more dashes, the function immediately returns `"AI"`.

### Step 3 – Check for Parentheses

Count the opening parentheses.

```python
if text.count("(") >= 2:
    return "AI"
```

Two or more opening parentheses indicate two or more sets of parentheses, assuming valid matching sets.

### Step 4 – Count Long Words

Initialize a counter:

```python
long_words = 0
```

Loop through each word and create a cleaned version containing only alphabetic characters.

```python
for word in words:
    cleaned_word = ""

    for char in word:
        if char.isalpha():
            cleaned_word += char
```

### Step 5 – Check Word Length

Check whether the cleaned word contains at least seven letters.

```python
if len(cleaned_word) >= 7:
    long_words += 1
```

Increase the counter whenever a word satisfies the condition.

### Step 6 – Check the Total Number of Long Words

After processing all words:

```python
if long_words >= 3:
    return "AI"
```

If three or more qualifying words are found, return `"AI"`.

### Step 7 – Return Human

If none of the three conditions is satisfied:

```python
return "Human"
```

## 🧪 Test Cases

| Test | Expected Output | Detection Rule |
|---|---|---|
| Test 1 | `Human` | No rule satisfied |
| Test 2 | `Human` | Only one dash and one parenthesis set |
| Test 3 | `AI` | Two or more dashes |
| Test 4 | `AI` | Three or more long words |
| Test 5 | `AI` | Two or more parentheses sets |

**Result:** All five official challenge test cases passed. ✅

## 📚 Python Concepts Practised

- String Manipulation
- `split()` – Separating text into words
- `count()` – Counting character occurrences
- `isalpha()` – Checking alphabetic characters
- `len()` – Measuring string length
- Nested `for` loops
- Conditional Statements (`if`)
- Counter Variables
- String Building
- Early Returns
- Logical Problem Solving

## ⏱️ Complexity Analysis

Let `n` represent the total number of characters in the input text.

**Time Complexity: O(n)**

- Splitting the text takes linear time.
- Counting dashes and parentheses takes linear time.
- The nested loops process each character of the input words.
- The remaining checks take constant time.

**Auxiliary Space Complexity: O(n)**

The split words and temporary cleaned-word string require additional space proportional to the input size.

## 💡 What I Learned

This challenge helped me improve my understanding of Python string manipulation and character processing.

My key takeaways:

1. How to count specific characters using `count()`.
2. How to separate a sentence into words using `split()`.
3. How to remove punctuation by checking individual characters with `isalpha()`.
4. How to count words that satisfy a particular length condition.
5. How to combine multiple detection rules using conditional statements.
6. How early returns can simplify function logic.

Most importantly, I learned how to transform a set of text-based conditions into a structured Python solution.

## 🚀 Learning Journey

**Day 8 completed!**

Every challenge is helping me strengthen my Python fundamentals, improve my problem-solving skills, and become more confident as a developer.

One challenge at a time. One concept at a time. Continuous improvement.

---

**Repository:** freeCodeCamp Daily Coding Challenges  
**Language:** Python 🐍

**Keep Learning. Keep Building. Keep Growing.**