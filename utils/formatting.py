def format_book_data(data: dict)-> str:
    
    print(f" Название: {Colors.OKGREEN} {data['title']} {Colors.ENDC}, Автор {Colors.OKGREEN} {data['author']}{Colors.ENDC}, Жанр: {Colors.OKGREEN}{data['genre']}{Colors.ENDC}")

    


class Colors:
    HEADER = '\033[95m'
    OKBLUE = '\033[94m'
    OKCYAN = '\033[96m'
    OKGREEN = '\033[92m'
    WARNING = '\033[93m'
    FAIL = '\033[91m'
    ENDC = '\033[0m'
    BOLD = '\033[1m'
    UNDERLINE = '\033[4m'



# print("\032[0;33;40m Пример цветного вывода")
# print("\033[0;22;40m reser color")


# print(Colors.OKGREEN + 'Green')
# print(Colors.UNDERLINE + 'underline')
# print(Colors.HEADER + 'underline')
# print(Colors.OKCYAN + '.OKCYAN')

# print(Colors.WARNING + '.warning')
# print(Colors.BOLD + '.bold')
# print(Colors.OKBLUE + 'ok blue')
# print(Colors.ENDC + '.ENDC')