import csv
import os

FILENAME = "books.csv"


# ---------------- BOOK CLASS ----------------
class Book:
    def __init__(self, title, author, book_id, status="available"):
        self.title = title
        self.author = author
        self.book_id = book_id   # simple id instead of ISBN
        self.status = status

    def is_available(self):
        return self.status == "available"

    def issue(self):
        if self.status == "issued":
            raise Exception("Book already issued!")
        self.status = "issued"

    def return_book(self):
        if self.status == "available":
            raise Exception("Book is not issued!")
        self.status = "available"

    def to_list(self):
        return [self.title, self.author, self.book_id, self.status]

    def __str__(self):
        return f"{self.title} | {self.author} | ID: {self.book_id} | {self.status}"


# ---------------- INVENTORY CLASS ----------------
class Library:
    def __init__(self):
        self.books = []
        self.load_books()

    def load_books(self):
        if not os.path.exists(FILENAME):
            return

        try:
            with open(FILENAME, "r") as file:
                reader = csv.reader(file)
                for row in reader:
                    title, author, book_id, status = row
                    self.books.append(Book(title, author, book_id, status))
        except:
            print("Error reading file!")

    def save_books(self):
        with open(FILENAME, "w", newline="") as file:
            writer = csv.writer(file)
            for book in self.books:
                writer.writerow(book.to_list())

    def add_book(self, book):
        for b in self.books:
            if b.book_id == book.book_id:
                raise Exception("A book with this ID already exists!")

        self.books.append(book)
        self.save_books()

    def search(self, title):
        result = []
        for book in self.books:
            if title.lower() in book.title.lower():
                result.append(book)
        return result

    def get_book_by_id(self, book_id):
        for book in self.books:
            if book.book_id == book_id:
                return book
        return None


# ---------------- CLI MENU ----------------
def main():
    library = Library()

    while True:
        print("\n===== Library Menu =====")
        print("1. Add Book")
        print("2. Issue Book")
        print("3. Return Book")
        print("4. View All Books")
        print("5. Search Book")
        print("6. Exit")

        choice = input("Enter choice: ")

        # Add Book
        if choice == "1":
            title = input("Book Title: ")
            author = input("Author: ")
            book_id = input("Book ID: ")

            book = Book(title, author, book_id)
            try:
                library.add_book(book)
                print("Book added successfully!")
            except Exception as e:
                print("Error:", e)

        # Issue
        elif choice == "2":
            book_id = input("Enter Book ID to issue: ")
            book = library.get_book_by_id(book_id)

            if book:
                try:
                    book.issue()
                    library.save_books()
                    print("Book issued!")
                except Exception as e:
                    print("Error:", e)
            else:
                print("No book found with that ID.")

        # Return
        elif choice == "3":
            book_id = input("Enter Book ID to return: ")
            book = library.get_book_by_id(book_id)

            if book:
                try:
                    book.return_book()
                    library.save_books()
                    print("Book returned!")
                except Exception as e:
                    print("Error:", e)
            else:
                print("No book found with that ID.")

        # View All
        elif choice == "4":
            if not library.books:
                print("No books found.")
            else:
                for b in library.books:
                    print(b)

        # Search
        elif choice == "5":
            title = input("Enter title to search: ")
            result = library.search(title)

            if not result:
                print("No books found.")
            else:
                for b in result:
                    print(b)

        elif choice == "6":
            print("Goodbye!")
            break

        else:
            print("Invalid option! Try again.")


if __name__ == "__main__":
    main()
