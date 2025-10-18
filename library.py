print("Library Management System created using OOP concepts in Python by Abdul Malik")
class Book:#Base class
    def __init__(self,book):#list of books
        self.book = book
    def show_details_book(self):#show available books
        print("Books available in the library are:")
        for book in self.book:#iterate through list of books
            print(book)
    def add_book(self,book):#add new book to library
        self.book.append(book)
        print(f"The book {book} has been added to the library")
    def remove_book(self,book):#remove book from library
        if book in self.book:#check if book is available
            self.book.remove(book)#remove book from list
            print(f"the book {book} has been removed from the library")
        else:#book not available
            print(f"The boook {book} is not available in the library")
        
class Member(Book):#Derived class from Book
    def __init__(self,book,member_name):#initialize book and member name
        super().__init__(book)#initialize book from Book class
        self.member_name = member_name#initialize member name

    def issue_book(self,book,member_name):#issue book to member
        if book in self.book:#check if book is available
            self.book.remove(book)
            print(f"The book {book} has been issued to {member_name}")
        else:
            print(f"the book {book} is not available in the library")
    def return_book(self,book):#return book to library
        self.book.append(book)
        print(f"The book {book} has been returned to the library")

class Librarian(Member):#Derived class from Member
    def __init__(self,book,member_name,librarian_name,amount):#initialize book, member name, librarian name and amount
        Book.__init__(self,book)#initialize book from Book class
        Member.__init__(self,book,member_name)#initialize member name from Member class
        self.librarian_name = librarian_name
        self.amount = amount

    def track_due_date(self,book,member_name,due_date):#track due date of issued book
        print(f"The book {book} issued to {member_name} is due on {due_date}")
    
    def fine_member(self,member_name,amount):#fine member for late return
        print(f"The member {member_name} has been fined Rs{amount} due to late return of book")
    
    def manage_inventory(self):#manage library inventory
        print("managing library inventory")

    def track_fine(self,member_name,amount):#track fine for member
        print(f"Tracking fine for member {member_name}")
        print(f"Fine amount is Rs{amount}")
    def library_off(self):#library off message
        print("The library is closed now. please come back tomorrow")

#Example usage of the classes

books = Book(["Pyhton Basics","Data Science", "Machine Learning"])#Initial books available in library
books.show_details_book()#show available books
books.add_book("Deep Learning")#add new book
books.remove_book("Data Science")#remove a book
books.remove_book("Artificial Intelligence")#try to remove a book not in library
members = Member(["Python Basics", "Machine Learning","Deep Learning"],"Zaid")#create member
members.issue_book("Python Basics","Zaid")#issue book to member
members.issue_book("Data Science","Zaid")#try to issue book not in library
members.return_book("Python Basics")#return book to library
librarian = Librarian(["Pyhthon Basics","Machine Learning","Deep Learning"],"Zaid","Ayesha",100)#create librarian
librarian.track_due_date("Machine Learning","Zaid","2025-10-20")#track due date of issued book
librarian.fine_member("zaid",100)#fine member for late return
librarian.track_fine("Zaid",100)#track fine for member
librarian.manage_inventory()#manage library inventory
librarian.library_off()#library off message



    
