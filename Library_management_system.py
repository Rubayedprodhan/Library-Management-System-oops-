# Library Management System (Python, OOP)
from datetime import datetime
import json
import uuid

# -------------------- Models --------------------
class Book:
    def __init__(self, title, author, total_copies):
        self.id = str(uuid.uuid4())
        self.title = title
        self.author = author
        self.total_copies = total_copies
        self.available_copies = total_copies

    def to_dict(self):
        return {
            "id": self.id,
            "title": self.title,
            "author": self.author,
            "total_copies": self.total_copies,
            "available_copies": self.available_copies
        }

    @staticmethod
    def from_dict(data):
        b = Book(data['title'], data['author'], data['total_copies'])
        b.id = data['id']
        b.available_copies = data['available_copies']
        return b


class Member:
    def __init__(self, name):
        self.id = str(uuid.uuid4())
        self.name = name
        self.joined_at = datetime.utcnow().isoformat()

    def to_dict(self):
        return {"id": self.id, "name": self.name, "joined_at": self.joined_at}

    @staticmethod
    def from_dict(data):
        m = Member(data['name'])
        m.id = data['id']
        m.joined_at = data['joined_at']
        return m


class Loan:
    def __init__(self, book_id, member_id):
        self.id = str(uuid.uuid4())
        self.book_id = book_id
        self.member_id = member_id
        self.loaned_at = datetime.utcnow().isoformat()
        self.returned_at = None

    def to_dict(self):
        return {
            "id": self.id,
            "book_id": self.book_id,
            "member_id": self.member_id,
            "loaned_at": self.loaned_at,
            "returned_at": self.returned_at,
        }

    @staticmethod
    def from_dict(data):
        l = Loan(data['book_id'], data['member_id'])
        l.id = data['id']
        l.loaned_at = data['loaned_at']
        l.returned_at = data['returned_at']
        return l


# -------------------- Library Core --------------------
class Library:
    def __init__(self):
        self.books = {}
        self.members = {}
        self.loans = {}

    def add_book(self, title, author, copies):
        book = Book(title, author, copies)
        self.books[book.id] = book
        print(f"Book Added: {book.title}")
        return book

    def list_books(self):
        for b in self.books.values():
            print(f"{b.id} | {b.title} by {b.author} - {b.available_copies}/{b.total_copies}")

    def add_member(self, name):
        m = Member(name)
        self.members[m.id] = m
        print(f"Member Added: {m.name}")
        return m

    def list_members(self):
        for m in self.members.values():
            print(f"{m.id} | {m.name}")

    def borrow_book(self, book_id, member_id):
        if book_id not in self.books:
            print("Book not found!")
            return
        if member_id not in self.members:
            print("Member not found!")
            return
        book = self.books[book_id]
        if book.available_copies <= 0:
            print("No copies available!")
            return
        book.available_copies -= 1
        loan = Loan(book_id, member_id)
        self.loans[loan.id] = loan
        print(f"Book borrowed successfully! Loan ID: {loan.id}")

    def return_book(self, loan_id):
        if loan_id not in self.loans:
            print("Loan not found!")
            return
        loan = self.loans[loan_id]
        if loan.returned_at:
            print("Book already returned!")
            return
        loan.returned_at = datetime.utcnow().isoformat()
        self.books[loan.book_id].available_copies += 1
        print("Book Returned Successfully!")

    def to_dict(self):
        return {
            "books": [b.to_dict() for b in self.books.values()],
            "members": [m.to_dict() for m in self.members.values()],
            "loans": [l.to_dict() for l in self.loans.values()]
        }

    @staticmethod
    def from_dict(data):
        lib = Library()
        for b in data['books']:
            book = Book.from_dict(b)
            lib.books[book.id] = book
        for m in data['members']:
            mem = Member.from_dict(m)
            lib.members[mem.id] = mem
        for l in data['loans']:
            loan = Loan.from_dict(l)
            lib.loans[loan.id] = loan
        return lib


# -------------------- Persistence --------------------
DATA_FILE = "library_data.json"

def save_library(lib):
    with open(DATA_FILE, "w") as f:
        json.dump(lib.to_dict(), f, indent=2)

def load_library():
    try:
        with open(DATA_FILE, "r") as f:
            data = json.load(f)
            return Library.from_dict(data)
    except FileNotFoundError:
        return Library()


# -------------------- CLI --------------------
def main():
    lib = load_library()
    while True:
        print("""
===== Library Menu =====
1. Add Book
2. List Books
3. Add Member
4. List Members
5. Borrow Book
6. Return Book
7. Save & Exit
8. Exit without Saving
=======================
""")
        choice = input("Enter choice: ")
        if choice == "1":
            title = input("Title: ")
            author = input("Author: ")
            copies = int(input("Total Copies: "))
            lib.add_book(title, author, copies)
        elif choice == "2":
            lib.list_books()
        elif choice == "3":
            name = input("Member Name: ")
            lib.add_member(name)
        elif choice == "4":
            lib.list_members()
        elif choice == "5":
            book_id = input("Book ID: ")
            member_id = input("Member ID: ")
            lib.borrow_book(book_id, member_id)
        elif choice == "6":
            loan_id = input("Loan ID: ")
            lib.return_book(loan_id)
        elif choice == "7":
            save_library(lib)
            print("Data Saved. Exiting...")
            break
        elif choice == "8":
            print("Exiting without saving...")
            break
        else:
            print("Invalid choice!")


if __name__ == "__main__":
    main()
