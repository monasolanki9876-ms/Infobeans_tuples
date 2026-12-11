'''
=========================================
COMMON CHARACTER FINDER
=========================================

Enter two strings and find common characters.

Menu:
1. Enter First String
2. Enter Second String
3. Display Common Characters
4. Count Common Characters
5. Exit

Example:
String1: python
String2: typhoon

Output:
{p, t, h, o, n}'''

print("=========================================")
print("       COMMON CHARACTER FINDER")
print("=========================================")

str1 = ""
str2 = ""

while True:
    print("\nMenu:")
    print("1. Enter First String")
    print("2. Enter Second String")
    print("3. Display Common Characters")
    print("4. Count Common Characters")
    print("5. Exit")

    choice = int(input("Enter your choice: "))

    match choice:

        case 1:
            str1 = input("Enter First String: ")

        case 2:
            str2 = input("Enter Second String: ")

        case 3:
            common = ""

            for ch in str1:
                if ch in str2 and ch not in common:
                    common = common + ch

            print("Common Characters: {", end="")
            print(", ".join(common), end="")
            print("}")

        case 4:
            common = ""

            for ch in str1:
                if ch in str2 and ch not in common:
                    common = common + ch

            print("Count of Common Characters:", len(common))

        case 5:
            print("Program Exited.")
            break

        case _:
            print("Invalid Choice!")