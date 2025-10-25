from utils import database

USER_CHOICE = '''
Enter:
- 'a' to add new book, 'l' to list all books
- 'r' to mark book as read, 'd' to delete book
- 'q' to quit
your choice:'''

def get_books():
     books = database.list_books()

     for book in books:
          read = 'YES' if book['read']  else 'NO'
          print(f'{book['name']}, {book['author']}, read: {read}')

operations = {
    'a': database.add_book,
    'l': get_books,
    'r': database.read_book,
    'd': database.delete_book
}

def menu():
    database.create_file()
    user_input = input(USER_CHOICE)
    while user_input != 'q':
        if user_input == 'a':
            name = input('enter book name:')
            author = input('enter author name:')
            operation = operations[user_input]
            operation(name, author)
            user_input = input(USER_CHOICE)
        else:
            operation = operations[user_input]
            operation()
            user_input = input(USER_CHOICE)
        
    if user_input not in operations and user_input != 'q':
            print('unknown command')
            user_input = input(USER_CHOICE)

menu()