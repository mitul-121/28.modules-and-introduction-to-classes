class Book:
    def __init__(self, title):
        self.title = title

class Library:
    def __init__(self):
        self.Books = []
    def add_book(self, book):
        self.Books.append(book)
    def remove_book(self, book):
        self.Books.remove(book)
    def find_book(self, book):
        for bookk in self.Books:
            if bookk.title == book.title:
                return book.title
        return f'No book with title {book.title} was found'


book1 = Book("Python Book")
book2 = Book("C# Book")
book3 = Book("Java Book")

library = Library()
library.add_book(book1)
library.add_book(book2)
library.add_book(book3)
print(library.find_book(book3))
library.remove_book(book3)
print(library.find_book(book3))


