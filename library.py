
books = [
    {"title": "Things Fall Apart", "author": "Chinua Achebe", "available": True},
    {"title": "Dirty Secrets", "author": "Aurina", "available": True},
    {"title": "Holy Sinner", "author": "Aurina", "available": True},
    {"title": "The Alchemist", "author": "Paulo Caelho", "available": False},
    {"title": "The River Between", "author": "Ngugi wa Thiong'o", "available": True},
    {"title": "Jade Monroe", "author": "Jade Monroe", "available": False},
    {"title": "On and On", "author": "Aurina", "available": False},
    {"title": "Unknown Roots", "author": "Kitty Catty", "available": True}
]


def show_menu():
    print("\n== JUST A SIMPLE LIBRARY ==")
    print("1. View books")
    print("2. Add books")
    print("3. Search books")
    print("4. Borrow books")
    print("5. Return books")
    print("6. Remove books")
    print("7. Exit")


def View_books():
    for book in books:
        print(book["title"], book["author"], book["available"])


def Add_books():
    newbook = input("Enter the book's title: ").strip()
    newauthor = input("Enter the author's name: ").strip()

    for book in books:
        if book["title"].lower() == newbook.lower():
            print("This book already exists!")
            return

    new_book = {
        "title": newbook,
        "author": newauthor,
        "available": True
    }

    books.append(new_book)
    print("New book added!")


def Search_books():
    search_title = input("Enter the title of the book: ").strip()

    for book in books:
        if book["title"].lower() == search_title.lower():
            print("The book is found! Enjoy your reading")
            print("Title:", book["title"])
            print("Author:", book["author"])
            print("Available:", book["available"])
            return

    print("No book found!")


def Borrow_books():
    name = input("Enter the book title you want to borrow: ").strip()

    for book in books:
        if book["title"].lower() == name.lower():
            print("Title:", book["title"])
            print("Author:", book["author"])

            if book["available"]:
                book["available"] = False
                print("Book borrowed successfully!")
            else:
                print("This book is not available")

            return

    print("Book not found!")


def Return_books():
    name = input("Which book are you returning? ").strip()

    for book in books:
        if book["title"].lower() == name.lower():
            print("Title:", book["title"])
            print("Author:", book["author"])

            if book["available"] == False:
                book["available"] = True
                print("Book returned successfully!")
            else:
                print("The Book is already available!")

            return

    print("Book not found!")


def Remove_books():
    name = input("Enter the title of the book you want to remove: ").strip()

    for book in books:
        if book["title"].lower() == name.lower():
            print("Title:", book["title"])
            print("Author:", book["author"])

            books.remove(book)
            print("Book removed!")
            return

    print("Book not found!")


def main():
    while True:
        show_menu()
        choice = input("Choose an option: ")

        if choice == "1":
            View_books()
        elif choice == "2":
            Add_books()
        elif choice == "3":
            Search_books()
        elif choice == "4":
            Borrow_books()
        elif choice == "5":
            Return_books()
        elif choice == "6":
            Remove_books()
        elif choice == "7":
            print("Goodbye!")
            break
        else:
            print("Enter a valid option!")


main()
