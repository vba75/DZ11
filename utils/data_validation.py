def validate_book_data(data: dict)->bool:

    count = 0
    
    if len(data.get('title') ) < 3 and type(data.get('title') != "<class 'str'>"):
        return False
    else:
        return True
