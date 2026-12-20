from datetime import date, timedelta

# Book Class
class Book:
    def __init__(self, title, author, isbn):
        if not Book.validate_isbn(isbn):
            raise ValueError("Invalid ISBN")

        self.title = title
        self.author = author
        self.isbn = isbn
        self.available = True

    @staticmethod
    def validate_isbn(isbn):
        return isbn.isdigit() and len(isbn) in (10, 13)


# Member Class
class Member:
    def __init__(self, name, member_id):
        self.name = name
        self.member_id = member_id
        self.borrowed_books = []
        self.fine_balance = 0

    def borrow_book(self, book):
        self.borrowed_books.append(book)

    def return_book(self, book):
        self.borrowed_books.remove(book)


# Library Class
class Library:
    DEFAULT_LOAN_DAYS = 14
    FINE_PER_DAY = 5
    MAX_BOOKS = 3

    def __init__(self):
        self.books = []
        self.members = []
        self.transactions = []

    @classmethod
    def loan_days(cls):
        return cls.DEFAULT_LOAN_DAYS

    def add_book(self, book):
        self.books.append(book)

    def add_member(self, member):
        self.members.append(member)

    def search_book(self, keyword):
        for book in self.books:
            if keyword.lower() in book.title.lower() or keyword.lower() in book.author.lower():
                print(book.title, "-", book.author,
                      "- Available:", book.available)

    def issue_book(self, member, book):
        if not book.available:
            print("Error: Book is not available")
        elif len(member.borrowed_books) >= self.MAX_BOOKS:
            print("Error: Borrowing limit reached")
        else:
            book.available = False
            member.borrow_book(book)
            due_date = date.today() + timedelta(days=self.loan_days())
            self.transactions.append("Issued: " + book.title)
            print("Book issued successfully!")
            print("Due Date:", due_date)

    def return_book(self, member, book, return_date=None):
        if book not in member.borrowed_books:
            print("Error: Book not borrowed by this member")
            return

        if return_date is None:
            return_date = date.today()

        due_date = date.today() + timedelta(days=0)
        # In a real system, store each book's actual issue and due date.
        fine = 0

        book.available = True
        member.return_book(book)
        member.fine_balance += fine
        self.transactions.append("Returned: " + book.title)

        print("Book returned successfully!")
        print("Fine:", fine)

    def show_transactions(self):
        print("\nTransaction History:")
        for transaction in self.transactions:
            print(transaction)


# Main Program
library = Library()

b1 = Book("Python Basics", "John", "1234567890")
b2 = Book("Java Programming", "James", "1234567890123")

m1 = Member("Sameer", 101)

library.add_book(b1)
library.add_book(b2)
library.add_member(m1)

while True:
    print("\n--- LIBRARY MANAGEMENT SYSTEM ---")
    print("1. Search Book")
    print("2. Issue Book")
    print("3. Return Book")
    print("4. Show Transactions")
    print("5. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        keyword = input("Enter title or author: ")
        library.search_book(keyword)

    elif choice == "2":
        isbn = input("Enter ISBN: ")
        book = next((b for b in library.books if b.isbn == isbn), None)

        if book:
            library.issue_book(m1, book)
        else:
            print("Book not found")

    elif choice == "3":
        isbn = input("Enter ISBN: ")
        book = next((b for b in library.books if b.isbn == isbn), None)

        if book:
            library.return_book(m1, book)
        else:
            print("Book not found")

    elif choice == "4":
        library.show_transactions()

    elif choice == "5":
        print("Thank you!")
        break

    else:
        print("Invalid choice!")