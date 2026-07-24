"""List Overlap  
Exercise 5 (and Solution)
Take two lists, say for example these two: ComputerScience

  a = [1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89]
  b = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13]
and write a program that returns a list that contains only the elements that are common between the lists (without duplicates). Make sure your program works on two lists of different sizes.

Extras:

Randomly generate two lists to test this
Write this in one line of Python (don’t worry if you can’t figure this out at this point - we’ll get to it soon)"""

# what i am doing :
# 1. creating an empty list 
# 2. looping through everything in list 4 
# 3. checking if it also exists in b 
# 4. check for duplicates , that,s if it already exists in my list 
# 5. if yes  add to my empty list 
# 6. print 

a = [1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89]
b = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13]
result = []

for number in a :
    if number in b and number not in result:
        result.append(number)

print(result)        
