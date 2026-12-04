# PracticePython Solutions

![Tests](https://github.com/anyaevidence06-stack/PracticePython/actions/workflows/tests.yml/badge.svg)

My solutions to the first seven exercises from [PracticePython.org](https://www.practicepython.org/), written while learning Python in July 2026. Each exercise has its own folder with my solution and, for exercises 1–5, a write-up explaining my approach line by line.

## Learning path

The exercises build on each other. Here is what each one practises:

| Stage | Exercise | What it practises | What the solution does |
|---|---|---|---|
| **1. Input and output** | [01 Character Input](01_Character_Input) | `input()`, converting text to `int`, arithmetic, f-strings | Asks for a name and age, then prints the year the person turns 100 |
| | [02 Odd or Even](02_Odd_Or_Even) | The modulus operator `%`, `if` / `elif` | Says whether a number is odd or even; also checks whether 16 is a multiple of 4 |
| **2. Lists and loops** | [03 List Less Than Ten](03_List_Less_Than_Ten) | `for` loops, conditions, building a new list with `append()` | Keeps only the numbers in a list that are smaller than a limit the user enters |
| | [04 Divisors](04_Divisors) | `range()`, the modulus operator, collecting results | Lists every number that divides evenly into the user's number |
| | [05 List Overlap](05_List_Overlap) | Membership checks with `in`, avoiding duplicates | Finds the numbers two lists have in common, each listed once |
| **3. Strings** | [06 String Lists](06_String_Lists) | Treating a string as a sequence, slicing with `[::-1]`, `.lower()` | Says whether a word is a palindrome, ignoring capital letters |
| **4. Filtering** | [07 List Comprehensions](07_List_Comprehensions) | Filtering a list by a condition | Keeps only the even numbers from a list |

## Running an exercise

You need Python 3. No packages are required.

```bash
git clone https://github.com/anyaevidence06-stack/PracticePython.git
cd PracticePython
python 04_Divisors/main.py
```

Most exercises ask you to type something, for example:

```
Enter a number:12
[1, 2, 3, 4, 6, 12]
```

## Tests

The `tests/` folder checks every exercise. Each test runs a solution exactly as a person would: it types an input, then checks what the script prints. The solution files themselves are not changed or imported.

```bash
python -m unittest discover -s tests -v
```

There are 16 tests covering normal cases and edge cases, such as a limit below every number in the list, the divisors of 1 and of a prime number, zero as an even number, and a palindrome with a capital letter. They also run automatically on GitHub after every push (see the badge at the top).

## Project structure

```
PracticePython/
├── 01_Character_Input/       main.py + README.md
├── 02_Odd_Or_Even/           main.py + README.md
├── 03_List_Less_Than_Ten/    main.py + README.md
├── 04_Divisors/              main.py + README.md
├── 05_List_Overlap/          main.py + README.md
├── 06_String_Lists/          main.py + README.md (write-up not written yet)
├── 07_List_Comprehensions/   main.py + README.md (write-up not written yet)
├── tests/test_exercises.py
└── .github/workflows/tests.yml
```

## Known limitations

These are beginner solutions, and I've kept them as I first wrote them. What I'd improve next:

- **No input validation.** Exercises 01–04 crash with a `ValueError` if you type something that isn't a whole number.
- **Exercise 01 hardcodes the year 2026.** From 2027 its answer will be a year too early, and its test will fail. The fix is to use `datetime.date.today().year`.
- **Exercise 07 uses a loop, not a list comprehension.** The exercise asks for a one-line list comprehension, `[n for n in a if n % 2 == 0]`, which I haven't written yet.
- **Exercise 05's extras aren't attempted:** randomly generated lists and a one-line solution.
- **Exercises 06 and 07 don't have write-ups yet.**
- **The solutions are scripts, not functions.** They read input and print in one block, so they can only be tested by running the whole script.

## Credits

The exercise problems come from [PracticePython.org](https://www.practicepython.org/). The solutions and write-ups are my own. The tests, the automated test workflow and this README were added in December 2026.
