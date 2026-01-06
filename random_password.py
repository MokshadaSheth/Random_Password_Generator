import random
import string
import pyperclip

length = int(input("Enter Password Length: "))

use_lower = input("Include lowercase letters (y/n): ").lower()
use_upper = input("Include uppercase letters (y/n): ").lower()
use_digits = input("Include digits (y/n): ").lower()
use_symbols = input("Include symbols (y/n): ").lower()

characters = ""

if use_lower == 'y':
    characters+=string.ascii_lowercase

if use_upper == 'y':
    characters += string.ascii_uppercase

if use_digits == 'y':
    characters += string.digits

if use_symbols == 'y':
    characters += string.punctuation


if length < 5:
    print("Error: Password length must be greater than 4.")
elif characters == "":
    print("Error: Please select at least one character type.")
else:
    password = ""
    for i in range(length):
        password += random.choice(characters)
    
    print("\nGenerated Password: ",password)

    ans = input("Do you want to copy password?(y/n) ").lower()
    if ans == 'y':
        pyperclip.copy(password)
        print("--Password Copied to Clipboard!")