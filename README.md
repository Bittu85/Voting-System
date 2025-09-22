# Voting-System
# Age Voting Eligibility Checker

This is a simple Python program that checks if a person is eligible to vote based on their age.

## Description

The program prompts the user to enter their age. If the age is 18 or above, it prints "Can vote". Otherwise, it prints "Can not vote!".

## Usage

1. Run the Python script.
2. Enter your age when prompted.
3. The program will display whether you can vote or not.

## Author
Bittu

## Code

```python
age = int(input("Enter your age "))

if age >= 18:
    print("Can vote")
else:
    print("Can not vote!")

