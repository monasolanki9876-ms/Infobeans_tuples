'''
=========================================
LIBRARY ISBN MANAGER
=========================================

A library stores unique ISBN numbers of books.

Menu:
1. Add ISBN
2. Remove ISBN
3. Search ISBN
4. Display ISBN List
5. Count Books
6. Exit

Requirements:
- Use Set.
- Duplicate ISBNs are not allowed.'''


isbn = set()

while True:
    print("\n=========================================")
    print("        LIBRARY ISBN MANAGER")
    print("=========================================")
    print("1. Add ISBN")
    print("2. Remove ISBN")
    print("3. Search ISBN")
    print("4. Display ISBN List")
    print("5. Count Books")
    print("6. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        n = input("Enter ISBN: ")

        if n in isbn:
            print("ISBN already exists!")
        else:
            isbn.add(n)
            print("ISBN added successfully.")

    elif choice == 2:
        n = input("Enter ISBN to remove: ")

        if n in isbn:
            isbn.remove(n)
            print("ISBN removed successfully.")
        else:
            print("ISBN not found.")

    elif choice == 3:
        n = input("Enter ISBN to search: ")

        if n in isbn:
            print("ISBN found.")
        else:
            print("ISBN not found.")

    elif choice == 4:
        print("ISBN List:", isbn)

    elif choice == 5:
        print("Total Books:", len(isbn))

    elif choice == 6:
        print("Thank you!")
        break

    else:
        print("Invalid choice!")