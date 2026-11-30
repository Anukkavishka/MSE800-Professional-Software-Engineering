class SimpleLibraryManagementSystem:
    def __init__(self):
        self.books = []  # List to store book information as key value pairs

    def add_book(self, title, author):
        book = self.find_book_by_title(title)
        if not book:
            book = {
                'title': title,
                'author': author,
            }
            self.books.append(book)
        else:
            print("Book already exists.")

    def list_books(self):
        print("Listing all books:")
        for book in self.books:
            print(f"Title: {book['title']}, Author: {book['author']}")
        if not self.books:
            print("No books in the library.")

    def find_book_by_title(self, title):
        for book in self.books:
            if book['title'] == title:
                return book
        return None

    def remove_book_by_title(self, title):
        book = self.find_book_by_title(title)
        if book:
            self.books.remove(book)
            return True
        return False

    def search_books_by_title(self, title):
        book = self.find_book_by_title(title)
        result = []
        if not book:
            return result

        for book in self.books:
            if title.lower() in book['title'].lower():
                result.append(book)
        return result


# Continuos Execution for the Simple Book Management System
library = SimpleLibraryManagementSystem()
while True:
    print("\nSimple Library Management System")
    print("""Please use the following instructions when using the systems:
        \nAdd Books => ADD book_title,book_author
        \nRemove Book by Title => REMOVE book_title
        \nSearch Books by Title => SEARCH book_title
        \nExit => EXIT""")
    
    choice = input("\nEnter your command: ")

    if choice.lower().startswith('add'):
        title, author = choice[4:].split(',', maxsplit=1)
        library.add_book(title, author)
        library.list_books()
    elif choice.lower().startswith('remove'):
        title = choice[7:].strip()
        if library.remove_book_by_title(title):
            print(f"Book with title '{title}' removed successfully.")
        else:
            print("Book not found.")
        library.list_books()
    elif choice.lower().startswith('search'):
        title = choice[7:].strip()
        results = library.search_books_by_title(title)
        if results:
            for book in results:
                print(f"Book Found => Title: {book['title']}, Author: {book['author']}")
        else:
            print("Book not found.")
        library.list_books()
    elif choice.lower().startswith('exit'):
        break
    else:
        print("Invalid choice. Please try again.")
