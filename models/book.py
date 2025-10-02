class Book:
    book_list = {
        'History': {
            1:{
                'name':'Ghosts of Hiroshima',
                'author':'Charles Pellegrino',
                'count': 5
            },
            2:{
                'name':'A Thousand Ways to Die',
                'author':'Trymaine Lee',
                'count': 5
            },
            3:{
                'name':'Coming Up Short: A Memoir of My America',
                'author':'Robert B. Reich',
                'count': 5
            },
        },
        'Self-help': {
            1:{
                'name':'If I Could Tell You Just One Thing . . .',
                'author':'Richard Reed ',
                'count': 5
            },
            2:{
                'name':'The Daily Buddhist',
                'author':'Pema Sherpa',
                'count': 5
            },
            3:{
                'name':'Never Lose Again',
                'author':'Steven Babitsky',
                'count': 5
            },
        },
        'Science Fiction': {
            1:{
                'name':'The World That We Knew',
                'author':'Alice Hoffman ',
                'count': 5
            },
            2:{
                'name':'Under Loch and Key',
                'author':'Lana Ferguson',
                'count': 5
            },
            3:{
                'name':'Return to Sender',
                'author':'Craig Johnson',
                'count': 5
            },
        },
    }

    #checking if input is integer
    @classmethod
    def check_integer(cls):
        while True:
            value = input("Enter number of books: ")
            try:
                int_value = int(value)
                return int_value
            except ValueError:
                 print(f"{value} is not a valid integer string")

    #checking if input category is the same as category in list
    @classmethod
    def check_category(cls, value):
        books = Book.book_list
        exist = False
        for category in books.keys():
            if value == category:
                exist = True
        return exist
    
    #cleaning user input with capitalize method
    @classmethod
    def clean_string(self, str):
        new_string = str.capitalize()
        return new_string
    
    #checking user input for Yes and No
    @classmethod
    def check_user_input(cls, user_input):
        validation = ['y','n']
        while user_input.lower() not in validation:
            user_input = input("Invalid value! Try again: ")
        
        if user_input.lower() == 'y':
            return True
        else:
            return False
        
    #choosing category and id 
    @classmethod
    def choose_category_id(cls, books, action):
        choosen_category = cls.clean_string(input("Choose category: ")) 

        while not cls.check_category(choosen_category):
            choosen_category = cls.clean_string(input("That category isnt available. Try again: ")) 

        available_ids = []
        print("All available titles for choosen category:")
        for key,val in books[choosen_category].items():
            print(f"id - {key} -> {val['name']}, by {val['author']}")
            available_ids.append(key)
        
        choosen_id = int(input(f"Please enter id of a book you want to {action}: "))

        while choosen_id not in available_ids:
           choosen_id = int(input("Invalid input. Please enter id that is available: "))
        
        return choosen_category,choosen_id

    #adding books to stock
    def adding_books(self):
        books = Book.book_list

        name = input("Enter title of the book: ")
        author = input("Enter author of the book: ")
        count = self.check_integer()

        category = input("What category is your book: ")
        clean_category = self.clean_string(category)

        if self.check_category(clean_category):
            next_id = max(books[clean_category].keys())+1
            books[clean_category][next_id] = {
                'name': name,
                'author': author,
                'count': count
            }
        else:
            books[clean_category] = {
                1: {
                    'name': name,
                    'author': author,
                    'count': count
                }
            }
    
    #edit book
    def edit_book(self):
        books = Book.book_list

        print("\nAll available categories:")
        for category in books.keys():
            print(f"-> {category}")

        choosen_category, choosen_id = self.choose_category_id(books, 'edit')

        #changing title
        if self.check_user_input(input("Do you want to change title? ")):
            name = input("Enter new title: ")
        else:
            name = ''

        #changing author
        if self.check_user_input(input("Do you want to change author? ")):
            author = input("Enter new author: ")
        else:
            author = ''

        #changing count
        if self.check_user_input(input("Do you want to change count? ")):
            count = input("Enter new count: ")
        else:
            count = None

        books[choosen_category][choosen_id]['name'] = name if name != '' else books[choosen_category][choosen_id]['name']
        books[choosen_category][choosen_id]['author'] = author if author != '' else books[choosen_category][choosen_id]['author']
        books[choosen_category][choosen_id]['count'] = count if count != None else books[choosen_category][choosen_id]['count']

        print("\nChange saved!\n")

    #delete book
    def delete_book(self):
        books = Book.book_list

        print("\nAll available categories:")
        for category in books.keys():
            print(f"-> {category}")

        choosen_category, choosen_id = self.choose_category_id(books, 'delete')
        
        removed_value = books[choosen_category].pop(choosen_id)
        print(f"You have removed: {removed_value['name']}")
            
    #printing books in stock
    def print_books(self):
        books = Book.book_list

        print("\n+---------Books----------+")
        for category,items in books.items():
            print(category)
            print("--------------------------")
            for value in items.values():
                print(f"Title: {value['name']}")
                print(f"Author: {value['author']}")
                print(f"Count: {value['count']}\n")
        print("+------------------------+\n")