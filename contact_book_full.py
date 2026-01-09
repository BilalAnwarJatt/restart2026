import json
import os

# File paths
contacts_file = "contacts.json"
books_file = "books.json"

# Load or initialize contacts
if os.path.exists(contacts_file):
    with open(contacts_file, "r") as f:
        contacts = json.load(f)
else:
    contacts = []

# Load or initialize books
if os.path.exists(books_file):
    with open(books_file, "r") as f:
        books = json.load(f)
else:
    # Initialize with 5 sample books in different sections
    books = [
        {"title": "Python Basics", "author": "John Doe", "section": "Programming"},
        {"title": "Deep Learning", "author": "Jane Smith", "section": "AI"},
        {"title": "World History", "author": "Albert Brown", "section": "History"},
        {"title": "Cooking 101", "author": "Mary Johnson", "section": "Cooking"},
        {"title": "Astronomy Today", "author": "Carl Sagan", "section": "Science"},
    ]

def save_data():
    with open(contacts_file, "w") as f:
        json.dump(contacts, f, indent=4)
    with open(books_file, "w") as f:
        json.dump(books, f, indent=4)

def add_contact():
    name = input("Enter contact name: ")
    phone = input("Enter phone number: ")
    contacts.append({"name": name, "phone": phone})
    save_data()
    print("✅ Contact added!")

def view_contacts():
    print("\n📇 Contacts List:")
    if not contacts:
        print("No contacts found.")
    for i, contact in enumerate(contacts, 1):
        print(f"{i}. {contact['name']} - {contact['phone']}")
    print()

def search_contact():
    query = input("Enter name to search: ").lower()
    results = [c for c in contacts if query in c["name"].lower()]
    if results:
        print("\n🔍 Search Results:")
        for c in results:
            print(f"{c['name']} - {c['phone']}")
    else:
        print("No contacts found.")
    print()

def add_book():
    title = input("Enter book title: ")
    author = input("Enter author: ")
    section = input("Enter section: ")
    books.append({"title": title, "author": author, "section": section})
    save_data()
    print("✅ Book added!")

def view_books():
    print("\n📚 Books List:")
    if not books:
        print("No books found.")
    for i, book in enumerate(books, 1):
        print(f"{i}. {book['title']} by {book['author']} - Section: {book['section']}")
    print()

def search_book():
    query = input("Enter book title or author to search: ").lower()
    results = [b for b in books if query in b["title"].lower() or query in b["author"].lower()]
    if results:
        print("\n🔍 Search Results:")
        for b in results:
            print(f"{b['title']} by {b['author']} - Section: {b['section']}")
    else:
        print("No books found.")
    print()

def main_menu():
    while True:
        print("""
======== Contact & Book Manager ========

1. Add Contact
2. View Contacts
3. Search Contact
4. Add Book
5. View Books
6. Search Book
7. Save Data
8. Exit
""")
        choice = input("Enter your choice: ")
        if choice == "1":
            add_contact()
        elif choice == "2":
            view_contacts()
        elif choice == "3":
            search_contact()
        elif choice == "4":
            add_book()
        elif choice == "5":
            view_books()
        elif choice == "6":
            search_book()
        elif choice == "7":
            save_data()
            print("✅ Data saved!")
        elif choice == "8":
            save_data()
            print("👋 Goodbye!")
            break
        else:
            print("❌ Invalid choice, try again.")

if __name__ == "__main__":
    main_menu()
