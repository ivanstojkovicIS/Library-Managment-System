class User:
    id = 1
    def __init__(self,name,password,email):
        self.id = User.id
        User.id += 1
        self.name = name
        self.password = password
        self.email = email

    #for displaying information
    def __repr__(self):
        return f"{self.id} - {self.name}"


