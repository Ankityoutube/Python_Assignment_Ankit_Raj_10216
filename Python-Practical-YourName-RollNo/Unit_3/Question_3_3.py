# Name: Ankit Raj
# ERP: RU-25-10216
# Unit: 3
# Question Number: 3.3

from datetime import date, timedelta


class Book:
    def __init__(self, isbn, title, author):
        if not self.validate_isbn(isbn):
            raise ValueError("ISBN must contain 10 or 13 digits.")
        self.isbn = isbn
        self.title = title
        self.author = author
        self.available = True

    @staticmethod
    def validate_isbn(isbn):
        return isbn.isdigit() and len(isbn) in (10, 13)


class Member:
    def __init__(self, member_id, name):
        self.member_id = member_id
        self.name = name
        self.borrowed_books = []
        self.fine_balance = 0.0


class Library:
    default_loan_days = 14

    def __init__(self):
        self.catalog = {}
        self.members = {}
        self.transactions = []

    @classmethod
    def set_default_loan_days(cls, days):
        if days <= 0:
            raise ValueError("Loan days must be positive.")
        cls.default_loan_days = days

    def add_book(self, book):
        if book.isbn in self.catalog:
            raise ValueError("A book with this ISBN already exists.")
        self.catalog[book.isbn] = book

    def add_member(self, member):
        if member.member_id in self.members:
            raise ValueError("Member ID already exists.")
        self.members[member.member_id] = member

    def search(self, query):
        query = query.lower()
        return [book for book in self.catalog.values()
                if query in book.title.lower() or query in book.author.lower()]

    def issue_book(self, isbn, member_id):
        book = self.catalog.get(isbn)
        member = self.members.get(member_id)
        if book is None or member is None:
            raise ValueError("Book or member not found.")
        if not book.available:
            raise ValueError("Book is currently unavailable.")
        if len(member.borrowed_books) >= 3:
            raise ValueError("A member can borrow a maximum of 3 books.")
        due_date = date.today() + timedelta(days=self.default_loan_days)
        book.available = False
        member.borrowed_books.append((isbn, due_date))
        self.transactions.append(f"{date.today()}: {member.name} borrowed {book.title}")
        return due_date

    def return_book(self, isbn, member_id):
        member = self.members.get(member_id)
        book = self.catalog.get(isbn)
        if member is None or book is None:
            raise ValueError("Book or member not found.")
        loan = next((item for item in member.borrowed_books if item[0] == isbn), None)
        if loan is None:
            raise ValueError("This member has not borrowed that book.")
        due_date = loan[1]
        late_days = max(0, (date.today() - due_date).days)
        fine = late_days * 5
        member.fine_balance += fine
        member.borrowed_books.remove(loan)
        book.available = True
        self.transactions.append(f"{date.today()}: {member.name} returned {book.title}; fine Rs. {fine}")
        return fine


library = Library()

while True:
    print("\n--- LIBRARY MANAGEMENT SYSTEM ---")
    print("1. Add book")
    print("2. Register member")
    print("3. Search book")
    print("4. Issue book")
    print("5. Return book")
    print("6. Show transactions")
    print("7. Change default loan days")
    print("0. Exit")
    choice = input("Enter choice: ").strip()

    try:
        if choice == "0":
            break
        elif choice == "1":
            library.add_book(Book(input("ISBN (10 or 13 digits): ").strip(),
                                  input("Title: ").strip(), input("Author: ").strip()))
            print("Book added.")
        elif choice == "2":
            library.add_member(Member(input("Member ID: ").strip(), input("Member name: ").strip()))
            print("Member registered.")
        elif choice == "3":
            results = library.search(input("Enter title or author: "))
            for book in results:
                print(book.isbn, "-", book.title, "by", book.author,
                      "| Available" if book.available else "| Issued")
            if not results:
                print("No matching books found.")
        elif choice == "4":
            due = library.issue_book(input("ISBN: ").strip(), input("Member ID: ").strip())
            print("Book issued. Due date:", due)
        elif choice == "5":
            fine = library.return_book(input("ISBN: ").strip(), input("Member ID: ").strip())
            print(f"Book returned. Late fine: Rs. {fine:.2f}")
        elif choice == "6":
            for transaction in library.transactions:
                print(transaction)
            if not library.transactions:
                print("No transactions yet.")
        elif choice == "7":
            Library.set_default_loan_days(int(input("Enter loan days: ")))
            print("Default loan period updated.")
        else:
            print("Invalid choice.")
    except ValueError as error:
        print("Error:", error)

print("Library system closed.")
