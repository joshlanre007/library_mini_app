"""
 Library Information system
 Book Class - 
 Author, Book Title, ISBN, Genre, Publisher, Year of Publication
 Book Method -
 Borrow, Return, 
"""

import json
class Book:
    def __init__ (self, id: int, author: str, title: str, isbn: int, genre: str, publisher: str, year: int):
        self.id = id
        self.author = author
        self.title = title
        self.isbn = isbn
        self.genre = genre
        self.publisher = publisher
        self.year = year
    
    def borrow (self, user_id, date, duration, book_id):
        pass

    def add (self):
        data = {
            "id" : self.id,
            "author" : self.author,
            "title" : self.title,
            "isbn" : self.isbn,
            "genre" : self.genre,
            "publisher" : self.publisher,
            "year" : self.year
        }
        with open("library.json", "a") as file:
            json.dump (data, file, indent = 4)
            return f"The book - {self.title} has been added to shelf successfully."
        
#usage
book1 = Book(1, "Eke Uchenna", "Principles of Programming", 2232, "Non Fiction", "Eke Uchenna Publishers", 2012)

book2 = Book(2, "Irene Ezechi", "Intro to Python", 34534, "Non Fiction", "IE Prints", 2003)

print (book1.add())
print (book2.add())