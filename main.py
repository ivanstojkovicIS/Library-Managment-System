from models import User, Library, Program, Book

def main():
    val = True
    library = Library()
    books = Book()
    while val:
        choosen_num = Program.options('Log in','Register','See books','Exit program')
        val = Program.match_user_input(num = choosen_num, 
                                 first = library.loged_in, 
                                 second = library.add_user,
                                 third = books.print_books,
                                 fourth = Program.exit_program)

if __name__=="__main__":
    main()