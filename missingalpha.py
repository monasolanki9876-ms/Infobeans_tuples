'''
=========================================
MISSING ALPHABET FINDER
=========================================

Enter a sentence and find which
alphabets are missing.

Menu:
1. Enter Sentence
2. Display Missing Alphabets
3. Count Missing Alphabets
4. Exit

Requirements:
- Use Set containing a-z'''


import string

alphabets = set(string.ascii_lowercase)
sentence = ""

while True:
    print("\n=========================================")
    print("        MISSING ALPHABET FINDER")
    print("=========================================")
    print("1. Enter Sentence")
    print("2. Display Missing Alphabets")
    print("3. Count Missing Alphabets")
    print("4. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        sentence = input("Enter a sentence: ").lower()
        print("Sentence stored successfully.")

    elif choice == 2:
        present = set(sentence)
        missing = alphabets - present

        print("Missing Alphabets:")
        print(sorted(missing))

    elif choice == 3:
        present = set(sentence)
        missing = alphabets - present

        print("Count Missing Alphabets =", len(missing))

    elif choice == 4:
        print("Program Ended.")
        break

    else:
        print("Invalid Choice!")