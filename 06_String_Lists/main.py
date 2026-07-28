# PracticePython - Exercise 6: String Lists

# Ask the user for a string and print out whether this string is a palindrome or not.

# A palindrome is a word or phrase that reads the same forwards and backwards.

word = input("Give me a word: ").lower()

reversed_text = word[::-1]

if word == reversed_text:
    print("This word is a palindrome")

else :
    print("This word is not a palindrome")
    
