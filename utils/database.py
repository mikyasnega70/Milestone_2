from .database_connection import DatabaseConnection
#from typing import List, Dict

books_file = 'book.json'

def create_file():
    with DatabaseConnection('data.db') as connection:
        cursor = connection.cursor()

        cursor = connection.execute('CREATE TABLE IF NOT EXISTS books (name text primary key, author text, read integer)')


def add_book(name, author):
    books = list_books()
    is_true = True
    with DatabaseConnection('data.db') as connection:
        cursor = connection.cursor()
        for book in books:
            if book['name'] == name and book['author'] == author:
                is_true = True
                print('book already exist')
            else:
                is_true = False
        if is_true == False:
            cursor = connection.execute('INSERT INTO books VALUES(?, ?, 0)', (name, author))



def list_books():
    with DatabaseConnection('data.db') as connection:
        cursor = connection.cursor()

        cursor = connection.execute('SELECT * FROM books')
        books = [{'name': row[0], 'author': row[1], 'read': row[2]} for row in cursor.fetchall()]

    return books

def read_book():
    name = input('enter book name:')
    with DatabaseConnection('data.db') as connection:
        cursor = connection.cursor()

        cursor = connection.execute('UPDATE books SET read = 1 WHERE name =?', (name,))


def delete_book():
    name = input('enter book name:')
    with DatabaseConnection('data.db') as connection:
        cursor = connection.cursor()

        cursor = connection.execute('DELETE FROM books WHERE name =?', (name,))
    