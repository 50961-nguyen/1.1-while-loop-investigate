## Setup
1. Git clone this repository into your Unit 1 investigate folder.
2. Create a new file called while_loop_investigate.py

## Instructions
Run the code first, see what the output is. Does it make sense? If you don't understand WHY something outputs the way it does, ask me. This step is really important.

Modify each loop according to the given #TODO.

## Code
```python
"""
author:
date:
While Loops Investigation
"""

separator = "-" * 10

# Asks the user to input a word until it is exactly 6 letters long
# TODO: Ask the user to input a word until it is longer than 10 letters
# Use the prompt: 'Please enter a word longer than 10 letters: '
word = input("Please enter a 6 letter long word: ")
while len(word) != 6:
    word = input("Please enter a 6 letter long word: ")

# TODO: Change the print below to: print(f'Your long word is {word}')
print(f"Your 6 letter word is {word}")

print(separator)

# Asks the user to input a word until it starts with a capital
# TODO: Ask the user to input a word until the whole word is uppercase [Google]
# Use the prompt: 'Please enter an uppercase word: '
word = input("Please enter a word that starts with a capital: ")
while not word[0].isupper():
    word = input("Please enter a word that starts with a capital: ")

# TODO: Change the print below to: print(f'Your uppercase word is: {word}')
print(f"Word that starts with capital: {word}")

print(separator)

# TODO: Ask the user for input until their input `is_numeric` (hint hint).
# after the while loop, convert the user's input to an integer!
number = input("Please enter a number: ")
# While loop goes here

number = int(number)
print(type(number))

print(separator)

# Asks the user to input a password until it is at least 8 characters long
# TODO: Ask the user to input a password until it is at least 12 characters long
# Use the prompt: 'Please enter a password (at least 12 characters): '
password = input("Please enter a password (at least 8 characters): ")
while len(password) < 8:
    password = input("Please enter a password (at least 8 characters): ")

# TODO: Change the print below to: print(f'Your secure password has been set!')
print(f"Your password has been set!")

print(separator)

# Asks the user to input a number until it is positive
# TODO: Ask the user to input a number until it is negative
# Use the prompt: 'Please enter a negative number: '
num = input("Please enter a positive number: ")
while int(num) <= 0:
    num = input("Please enter a positive number: ")
# TODO: Change the print below to: print(f'Your negative number is {num}')
print(f"Your positive number is {num}")

```