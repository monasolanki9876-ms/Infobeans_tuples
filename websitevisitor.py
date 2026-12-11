'''
=========================================
WEBSITE VISITOR TRACKING SYSTEM
=========================================

A website stores unique visitor IDs.

Menu:
1. Add Visitor
2. Remove Visitor
3. Check Visitor
4. Display All Visitors
5. Count Unique Visitors
6. Clear Visitor Data
7. Exit

Requirements:
- Use a set to store visitor IDs.
- Duplicate visitor IDs should not be stored.
- Use add(), remove(), and membership operations'''

visitors = set()

while True:
    print("\n=========================================")
    print("       WEBSITE VISITOR TRACKING SYSTEM")
    print("=========================================")
    print("1. Add Visitor")
    print("2. Remove Visitor")
    print("3. Check Visitor")
    print("4. Display All Visitors")
    print("5. Count Unique Visitors")
    print("6. Clear Visitor Data")
    print("7. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        visitor = input("Enter Visitor ID: ")

        if visitor in visitors:
            print("Visitor already exists.")
        else:
            visitors.add(visitor)
            print("Visitor added successfully.")

    elif choice == 2:
        visitor = input("Enter Visitor ID to remove: ")

        if visitor in visitors:
            visitors.remove(visitor)
            print("Visitor removed successfully.")
        else:
            print("Visitor not found.")

    elif choice == 3:
        visitor = input("Enter Visitor ID to check: ")

        if visitor in visitors:
            print("Visitor found.")
        else:
            print("Visitor not found.")

    elif choice == 4:
        print("All Visitors:")
        print(visitors)

    elif choice == 5:
        print("Count Unique Visitors =", len(visitors))

    elif choice == 6:
        visitors.clear()
        print("Visitor data cleared.")

    elif choice == 7:
        print("Program Ended.")
        break

    else:
        print("Invalid Choice!")