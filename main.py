from manager import LibraryManager

manager = LibraryManager()

while True:

    print("\n===== LIBRARY MANAGEMENT SYSTEM =====")
    print("1. Add Book")
    print("2. View Books")
    print("3. Search Book")
    print("4. Issue Book")
    print("5. Return Book")
    print("6. Delete Book")
    print("7. Exit")

    choice = input("Enter Choice: ")

    if choice == "1":
        manager.add_book()

    elif choice == "2":
        manager.view_books()

    elif choice == "3":
        manager.search_book()

    elif choice == "4":
        manager.issue_book()

    elif choice == "5":
        manager.return_book()

    elif choice == "6":
        manager.delete_book()

    elif choice == "7":
        print("Thank You")
        break

    else:
        print("Invalid Choice")