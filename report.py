from catalog import Library
from utils import format_book_data

def generate_report(library: Library):
    
    for record in library.books:
        format_book_data(record)