import re

class Program:
    @staticmethod
    def options(*args):
        num = 1
        for arg in args:
            print(f"{num}. {arg}")
            num += 1
        while True:
            user_input = input("Please enter number: ")
            try:
                int_value = int(user_input)
                return int_value
            except ValueError:
                print("Invalid input, error! Plesae try again.")


    @staticmethod
    def exit_program():
        answer = ['y','n']
        user_input = input("Do you want to quit? (y - yes, n- no) ")
        while user_input.lower() not in answer:
            user_input = input("Invalid input! Please try again (y - yes, n - no)")
    
        if (user_input.lower() == 'y'):
            return False
        else:
            return True
    
    @staticmethod
    def email_validation(email):
        pattern = (r"^(?!\.)(?!.*\.\.)[a-zA-Z0-9.!#$%&'*+/=?^_`{|}~-]+"r"@[a-zA-Z0-9-]+\.[a-zA-Z]{2,}$")
        while re.match(pattern, email) is None:
            email = input("Your email is invalid! Please try again: ")
        
        return email
    
    @staticmethod
    def match_user_input(num,**kwargs):
        mapping = list(kwargs.values())
        if 1 <= num <= len(mapping):
            result = mapping[num-1]()
            if result is False:
                return False
            else:
                return True
        else:
            print("Invalid choice!")


