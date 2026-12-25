def add_contact(book):
    name = input("Name: ").strip().title()
    if not name:
        print("Name cannot be empty.")
    elif name in book:
        print("Contact already exists. Use Update instead.")
    else:
        book[name] = input("Phone number: ").strip()
        print(name, "added.")

def search_contact(book):
    name = input("Name to search: ").strip().title()
    if name in book:
        print(name, ":", book[name])
    else:
        print("Contact not found.")

def update_number(book):
    name = input("Name to update: ").strip().title()
    if name in book:
        book[name] = input("New number: ").strip()
        print("Number updated.")
    else:
        print("Contact not found.")

def delete_contact(book):
    name = input("Name to delete: ").strip().title()
    if name in book:
        del book[name]
        print(name, "deleted.")
    else:
        print("Contact not found.")

def main():
    book = {}
    while True:
        print("\n1.Add  2.Search  3.Update  4.Delete  5.Exit")
        choice = input("Enter choice: ").strip()
        if choice == "1":
            add_contact(book)
        elif choice == "2":
            search_contact(book)
        elif choice == "3":
            update_number(book)
        elif choice == "4":
            delete_contact(book)
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Try again.")

main()
