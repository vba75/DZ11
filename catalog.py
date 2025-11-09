from utils.data_validation import validate_book_data
from utils.formatting import Colors
class Library():

    books = []

    def __init_(self):
        self.books = []
   
    def add_book(self, title: str, author: str, genre: str):
        
        record = {'title': title, 'author': author, 'genre':genre}
        
        if validate_book_data(record):
            self.books.append(record)
        else:
            print('Сведения должны быть полными : автор, название и жанр обязательны')



    def find_book(self, title='', author='', genre='' ):

        book = {}
        flag = False
        details =''

       
        if len(title) > 0:
            for record in self.books:
                if record.get('title') == title:
                    flag= True
                    book  = record
                    details = f" c названием {title}" 
                

        if len(author) > 0 :
            for record in self.books:
                if record.get('author') == author:
                    flag= True
                    book  = record
                    details = f" Автора {author} "

        if len(genre) > 0 :
            for record in self.books:
                if record.get('genre') == genre:
                    flag= True
                    book  = record
                    details= f" Жанра {genre}"



        if flag :
            print(Colors.OKGREEN, 'Книга' + details+ ' найдена!', Colors.ENDC)
            print("Название: ", book.get('title'), "Автор: ", book.get('author')  , "Жанр: ", book.get('genre') )

        else:     
            print(Colors.WARNING, 'Книга' + details + ' не найдена!', Colors.ENDC)









    
    def remove_book(self, title: str ):
        result = 0
        
        for record in self.books:
            if record.get('title') == title:
                self.books.remove(record)
                result +=1
            
            
        if  result > 0:
            print(Colors.OKGREEN +'Книга удалена ' + Colors.ENDC)
        else:
            print(Colors.WARNING + 'Книга не найдена' + Colors.ENDC)
