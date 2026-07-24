# Exercise 5: List Overlap

## Problem

Given two lists:

```python
a = [1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89]

b = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13]
```

Create a program that returns a new list containing only the elements that are common between both lists.

The final list should:
- Only contain numbers that exist in both lists.
- Not contain duplicates.
- Work even if the two lists have different sizes.

Expected output:

```python
[1, 2, 3, 5, 8, 13]
```

---

# My Approach

To solve this problem, I broke it into smaller steps:

1. Create an empty list called `result` to store the common elements.

2. Loop through every element in list `a`.

3. Check if the current element also exists inside list `b`.

4. Check if the element is not already inside `result` to prevent duplicates.

5. If both conditions are true, add the element to the `result` list.

6. Print the final list.

---

# Concepts Learned

## 1. For Loops

A `for` loop allows us to go through each element in a list one at a time.

Example:

```python
for number in a:
```

This means:

"Take every item inside list `a` and temporarily store it inside the variable `number`."

For example:

```python
a = [1, 2, 3]

for number in a:
    print(number)
```

Output:

```
1
2
3
```

---

## 2. The `in` Keyword

The `in` keyword checks whether an element exists inside a list.

Example:

```python
if number in b:
```

This asks:

"Does this number exist inside list `b`?"

Example:

```python
5 in [1, 2, 3, 4, 5]
```

Result:

```
True
```

---

## 3. The `not in` Keyword

`not in` checks if something does NOT exist in a list.

Example:

```python
if number not in result:
```

This prevents duplicates.

Without this check:

```python
a = [1, 1, 2]
```

The result could become:

```python
[1, 1, 2]
```

With `not in`, we only keep:

```python
[1, 2]
```

---

## 4. Boolean Logic: `and`

The `and` operator requires both conditions to be True.

Example:

```python
if number in b and number not in result:
```

This means:

Condition 1:
- The number must exist in list `b`.

Condition 2:
- The number must not already exist in `result`.

Only when both are True will Python run:

```python
result.append(number)
```

---

# Final Code

```python
a = [1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89]

b = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13]

result = []

for number in a:
    if number in b and number not in result:
        result.append(number)

print(result)
```

Output:

```
[1, 2, 3, 5, 8, 13]
```

---

# Key Takeaway

This exercise helped me understand how to combine multiple Python concepts together:

- Lists
- For loops
- Conditional statements
- The `in` keyword
- The `not in` keyword
- The `append()` method
- Boolean logic using `and`

Instead of just checking one condition, I learned how to create multiple checks before modifying a list.
