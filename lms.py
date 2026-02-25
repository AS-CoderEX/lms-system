#this is a library management system program

class User:
    
    u_data = {"admin":"admin001",'aman':'booklover'}

    def add(self):
        user_id = input("Enter user id - ")
        password = input("Enter your password - ")
        self.u_data[user_id] = password
        print("User Added Successfully")

    def delete(self):
        user_id = input("Enter user id - ")
        del self.u_data[user_id]

    def show(self):
        print(self.u_data)


class Books:

    b_data = {}

    def add(self):
        b_id = input("Enter Book ID - ")
        b_name = input("Enter Book name - ")
        b_author = input("Enter Author Name - ")
        t_units = int(input("Total number of units - "))
        self.b_data[b_id] = [b_name,b_author,t_units]
        
    def book_remove(self):
        b_id = input("Enter book id to remove - ")
        del self.b_data[b_id]

    def show(self):
        print(self.b_data)


class manage(User,Books):
    pass


login_checker = User()
login_checker.show()
