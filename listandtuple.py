books = []
def add_book():
    id = int(input("Enter book's id: "))
    title = input("Enter book's title: ")
    author = input("Enter author: ")
    year = int(input("Enter year: "))
    book = (id, title, author, year)
    books.append(book)
def find_by_id():
    id = int(input("Enter id: "))
    for book in books:
        if id == book[0]:
            print(book)
    else:
        print("Can not find the book")
def update_info():
    id = int(input("Enter id: "))
    for i, book in enumerate(books):
        if id == book[0]:
            new_title = input("Enter new title: ")
            new_author = input("Enter new author: ")
            new_year = input("Enter new year: ")
            book_new = (id, new_title, new_author, new_year)
            books[i]= book_new
            print("Book updated!")
            break
    else:
        print("Can not find the book")
def delete_book():
     id = int(input("Enter id: "))
     for book in books:
        if id == book[0]:
            books.remove(book)
            print("Book removed")
            break
     else:
        print("Can not find the book")
def display_all_book():
    for book in books:
        print(book)
def statitic_book():
    count = len(books)
    print(f"Total books: {count}")
    if books:
        print(max(book[3] for book in books))
        print(min(book[3] for book in books))
       
        
def main():
    while True:
        print("1. Add book")
        print("2. Find by id")
        print("3. Update info")
        print("4. Delete book")
        print("5. Display all books")
        print("6. Statitic book")
        print("7. Q or q to exit")
        choice = input("Enter your choice: ")
        if choice == "1":
            add_book()
        elif choice == "2":
            find_by_id()
        elif choice == "3":
            update_info()
        elif choice == "4":
            delete_book()
        elif choice == "5":
            display_all_book()
        elif choice == "6":
            statitic_book()
        elif choice == "Q" or choice == "q":
            break
main()
        
        
    
    