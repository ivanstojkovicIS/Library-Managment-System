from .user import User
from .book import Book
from .program import Program

class Library:
    session_user_id = None
    admin_name = 'admin'
    admin_password = 'password'
    admin_email = 'admin@email.com'
    admin_id = 0

    def __init__(self):
        self.library = {
            Library.admin_id:{
                'id' : Library.admin_id,
                'name': Library.admin_name,
                'password': Library.admin_password,
                'email' : Library.admin_email
            }
        }

    #adding user to library
    def add_user(self):
        name = input("Enter your name: ")
        password = input('Enter your password: ')
        email = Program.email_validation(input('Enter your email: '))

        user = User(name,password,email)
        self.library[user.id] = {}
        self.library[user.id]['id'] = user.id
        self.library[user.id]['name'] = user.name
        self.library[user.id]['password'] = user.password
        self.library[user.id]['email'] = user.email

        print("\nYou have sucessfully created account in library!")

    #for printing all the users in library
    def print_users(self):
        for key,value in self.library.items():
           print(f"User {key}")
           print(f"Username: {value['name']}\nEmail: {value['email']}\n")
        return
    
    #checking user input for Yes and No
    def check_user_input(self, user_input):
        validation = ['y','n']
        while user_input.lower() not in validation:
            user_input = input("Invalid value! Try again: ")
        
        if user_input.lower() == 'y':
            return True
        else:
            return False
        
    #Checking credentials
    def check_user_log_in_info(self):
        if len(self.library) != 0:
            cancel = False
            while cancel == False:
                check_name = input("Enter your name: ")
                check_pass = input("Enter your password: ")
                #finding user
                for usr in self.library.values():
                    if check_name == usr['name'] and check_pass == usr['password']:
                        Library.session_user_id = usr['id']
                        print('\nSuccessfully logged in')
                        return usr
                    
                print("Your credentials are inccorect! No user found")
                cancel = self.check_user_input(input("Cancel Log in? (y-yes,n-no): "))
            return False
        print("\nThere is no users in library!")
        return False

    #for printing user info
    def print_user_info(self):
        print("+-----------------------+")
        print(f"Name: {self.library[Library.session_user_id]['name']}")
        print(f"E-mail: {self.library[Library.session_user_id]['email']}")
        print("+-----------------------+")

    #Displaying info when loged in 
    def loged_in(self):
        var = self.check_user_log_in_info()
        books = Book()
        if var:
            while Library.session_user_id != None:
                if Library.session_user_id == 0:
                    choosen_num = Program.options('See books','See info','Change user info','Add books','Edit book','Delete book','Log out')
                    Program.match_user_input(num = choosen_num, 
                                             first = books.print_books,
                                             second = self.print_user_info, 
                                             third = self.change_user_info,
                                             fourth = books.adding_books,
                                             fifth = books.edit_book,
                                             sixth = books.delete_book,
                                             seventh = self.log_out)
                else:
                    choosen_num = Program.options('See books','See info','Change user info','Log out')
                    Program.match_user_input(num = choosen_num, 
                                             first = books.print_books,
                                             second = self.print_user_info, 
                                             third = self.change_user_info, 
                                             fourth = self.log_out)
    
    #loging out
    def log_out(self):
        Library.session_user_id = None
        print("You have successfully loged out!\n")
        return
    
    #change user info
    def change_user_info(self):
        self.print_user_info()

        name = input("Enter your new name:")
        email = input("Enter your new email:")

        if self.check_user_input(input("Do you want to change your password? (Y - yes, N - no) ")):
            password = input("Enter your new password:")
        else:
            password = self.library[Library.session_user_id]['password']

        self.library[Library.session_user_id]['name'] = name
        self.library[Library.session_user_id]['password'] = password
        self.library[Library.session_user_id]['email'] = email

    