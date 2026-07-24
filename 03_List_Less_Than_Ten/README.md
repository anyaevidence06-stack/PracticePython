# PracticePython Exercise 3 - List Less Than Ten

## Problem

Given a list of numbers, create a new list containing only the numbers that are smaller than a number entered by the user.

---

## My Solution

```python
a = [1, 1, 2, 3, 5, 8, 18, 21, 34, 55, 89]
b = []

limit = int(input("Enter a Number: "))

for number in a:
    if number < limit:
        b.append(number)

print(b)
```

---

## Line-by-Line Explanation

### Line 1

```python
a = [1, 1, 2, 3, 5, 8, 18, 21, 34, 55, 89]
```

This creates a list named `a` that stores all the numbers provided in the exercise. It is the original list that my program will search through.

---

### Line 2

```python
b = []
```

This creates an empty list.

My goal is to collect every number that meets the condition and store it here instead of printing each number immediately.

---

### Line 4

```python
limit = int(input("Enter a Number: "))
```

This asks the user to enter a number.

`input()` always returns text (a string), so I use `int()` to convert the user's input into an integer so that it can be compared with the numbers in the list.

---

### Line 6

```python
for number in a:
```

This is a **for loop**.

Its purpose is to go through every element inside list `a`, one item at a time.

During each loop, the current value is stored in the variable `number`.

For example:

- First iteration → `number = 1`
- Second iteration → `number = 1`
- Third iteration → `number = 2`
- ...
- Last iteration → `number = 89`

---

### Line 7

```python
if number < limit:
```

This checks whether the current number from the list is smaller than the number entered by the user.

If the condition is `True`, Python executes the next indented line.

If it is `False`, Python skips that line and moves to the next number in the list.

---

### Line 8

```python
b.append(number)
```

`append()` adds an item to the end of a list.

Whenever the current number satisfies the condition (`number < limit`), it is added to list `b`.

This gradually builds a new filtered list.

---

### Line 10

```python
print(b)
```

After the loop finishes checking every number, this displays the completed list containing only the numbers that satisfied the condition.

---

## Concepts I Practiced

- Lists
- Variables
- User Input
- Integer Conversion (`int()`)
- For Loops
- If Statements
- Comparison Operators (`<`)
- List Methods (`append()`)
- Building a New List

---

## Mistakes I Made

- Forgot the colon (`:`) after the `for` statement.
- Forgot the colon (`:`) after the `if` statement.
- Accidentally wrote `b.append(limit)` instead of `b.append(number)`.
- Learned that `number` is the current value from the list, while `limit` is the value entered by the user.

---

## What I Learned

- A `for` loop is used to iterate through every item in a list.
- The loop automatically assigns each item to the loop variable (`number`).
- `append()` adds items to a list one at a time.
- `input()` returns a string, so `int()` is needed when working with numbers.
- Programs can create a new list by filtering items that satisfy a condition.
