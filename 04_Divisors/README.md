# Exercise 4 - Divisors

## 📌 Problem

Create a program that asks the user for a number and prints a list of all the divisors of that number.

A divisor is a number that divides another number evenly, leaving no remainder.

For example:

- 20 → 1, 2, 4, 5, 10, 20
- 12 → 1, 2, 3, 4, 6, 12

---

## 💻 My Solution

```python
num = int(input("Enter a number: "))

divisor = []

for i in range(1, num + 1):
    if num % i == 0:
        divisor.append(i)

print(divisor)
```

---

## 🧠 Code Breakdown

### `num = int(input("Enter a number: "))`

- Prompts the user to enter a number.
- `input()` returns a string, so I used `int()` to convert it into an integer.

---

### `divisor = []`

Creates an empty list.

This list stores every number that divides the user's number evenly.

---

### `for i in range(1, num + 1):`

Loops through every number from **1 up to the user's number**.

I used `num + 1` because `range()` does **not include the last number**.

Example:

```python
range(1, 6)
```

produces:

```
1
2
3
4
5
```

---

### `if num % i == 0:`

Checks whether `i` divides `num` evenly.

The `%` operator returns the remainder after division.

If the remainder is `0`, then `i` is a divisor.

Example:

```python
20 % 5
```

returns

```
0
```

because 5 divides 20 evenly.

---

### `divisor.append(i)`

Adds the divisor to the list.

Every time Python finds another divisor, it stores it in the list.

---

### `print(divisor)`

Displays the completed list of divisors.

---

# 📝 What I Learned

## ✅ The `range()` function

`range(start, stop)` creates a sequence of numbers.

It includes the starting number but **does not include** the stopping number.

Example:

```python
range(1, 5)
```

produces:

```
1
2
3
4
```

---

## ✅ The `for` loop

A `for` loop repeats a block of code for every item in a sequence.

Example:

```python
for i in range(1, 6):
    print(i)
```

prints:

```
1
2
3
4
5
```

---

## ✅ The `%` (modulo) operator

The modulo operator returns the remainder after division.

Examples:

```python
10 % 2
```

returns

```
0
```

```python
10 % 3
```

returns

```
1
```

This is useful for checking whether one number divides another evenly.

---

## ✅ The `append()` method

`append()` adds an item to the end of a list.

Example:

```python
numbers = []

numbers.append(5)
numbers.append(8)
```

Result:

```
[5, 8]
```

---

# 🚧 Challenges I Faced

At first, I didn't know how to check every possible divisor.

My first instinct was to compare the numbers incorrectly, and I wasn't sure why `range()` was needed.

After learning how `range()` generates numbers one at a time and how the `for` loop uses those numbers, I understood why we check:

```python
num % i == 0
```

instead of

```python
i % num == 0
```

I also learned that `range(1, num)` would miss the number itself, so using `range(1, num + 1)` ensures the program checks every possible divisor.

---

# 🎯 Example Output

```
Enter a number: 12

[1, 2, 3, 4, 6, 12]
```
