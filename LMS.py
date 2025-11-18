library = []
def add_book():
    title = input("Enter book title: ")
    author = input("Enter author name: ")
    library.append({"title": title, "author": author, "available": True})
    print(f"Book '{title}' added successfully!\n")

def display_books():
    if not library:
        print("No books in library.\n")
        return
    print("\nAvailable Books:")
    for i, book in enumerate(library, 1):
        status = "Available" if book["available"] else "Not Available"
        print(f"{i}. {book['title']} by {book['author']} - {status}")
    print()

def borrow_book():
    display_books()
    title = input("Enter book title to borrow: ")
    for book in library:
        if book["title"].lower() == title.lower() and book["available"]:
            book["available"] = False
            print(f"You borrowed '{book['title']}'.\n")
            return
    print("Book not found or already borrowed.\n")

def return_book():
    title = input("Enter book title to return: ")
    for book in library:
        if book["title"].lower() == title.lower() and not book["available"]:
            book["available"] = True
            print(f"You returned '{book['title']}'.\n")
            return
    print("Book not found or not borrowed.\n")

while True:
    print("=== Library Management System ===")
    print("1. Add Book")
    print("2. Display Books")
    print("3. Borrow Book")
    print("4. Return Book")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_book()
    elif choice == "2":
        display_books()
    elif choice == "3":
        borrow_book()
    elif choice == "4":
        return_book()
    elif choice == "5":
        print("Exiting... Thank you!")
        break
    else:
        print("Invalid choice. Try again.\n")
