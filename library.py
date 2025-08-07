class Labrary:
    def __init__(self):
        self.books={}
        
    def add_book(self,title):
        self.books[title]='existing'
        print(f'the {title}is added')
    
    def view_books(self):
        if self.books:
            for books,situ in self.books.items():
                print(f'{books}:{situ}')
        else:
            print('the library is empty!')
    
    def borrow_book(self,name):
        if name in self.books and self.books[name]=='existing':
            self.books[name]='its borrowed'
        elif name in self.books and self.books[name]=='its borrowed':
            print('the book has been borrowed before')
        
        else:
            print('the book dosnt exist!')
    
    def returning(self,name):
          if name in self.books and self.books[name]=='its borrowed':
               self.books[name]='its returned back'

          elif name in self.books and self.books[name]=='existing':
            print('the book hasnt been borrowed')
           
          else:
            print('the book dosnt exist!')
         
            

def library_system():
    library=Labrary()
    while True:
        print(' press q for end it up')
        print('1.add:')
        print('2.view')
        print('3.borrowing')
        print('4.taking back')
        print('5.exit')
        input_user=input('choose a number ')
        if input_user=='1':
            input_user=input('the name of book ')
            library.add_book(input_user)
        elif input_user=='2':
            library.view_books()
        elif input_user=='3':
            user_input=input('wich book do you wanna borrow ') 
            library.borrow_book(user_input)
        elif input_user=='4':
            user_input=input('wich book do you wanna take it back ')
            library.returning(user_input)
        else:
            break
    
if __name__=='__main__':
    library_system()
        