
from catalog import *
from report import * 
import os
from utils.data_validation import *
from utils.formatting import *


os.system('cls')


my_lib = Library()
a= 10

my_lib.add_book('aaa0','bbbb','ccc1')
my_lib.add_book('aaa1','bbbb1','ccc1')
my_lib.add_book('aaa2','bbbb1','ccc2')
my_lib.add_book('aaa3','bbbb1','ccc3')
my_lib.add_book('aaa4','bbbb2','ccc4')
my_lib.add_book('aaa5','bbbb3','ccc5')
my_lib.add_book('aaa6','bbbb3','ccc5')


#print(*my_lib.books, 'Итого ' + str(len((my_lib.books)))  + ' книг',  sep="\n", )

my_lib.remove_book('aaa6') # удаление книги которая есть 
my_lib.remove_book('aaa7') # удаление того, чего нет

#print(*my_lib.books, 'Итого ' + str(len((my_lib.books)))  + ' книг',  sep="\n", )

#     def find_book(self, title='', author='', genre='' ):

my_lib.find_book(title='aaa3')
print('*' * 20)
my_lib.find_book( author='bbbb1')
print('*' * 20)
my_lib.find_book(genre='ccc1')

print('*' * 20)
generate_report(my_lib)