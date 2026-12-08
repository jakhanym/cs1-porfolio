#UserInformation.py


"""This program will prompt the user for their first name, last name, street 
address, town, state, and email. Then, display their information."""


class UserInformation:
    """UserInformation class will be used to store and print the users 
first name, last name, street address, town, state, and email."""



    def __init__(self, first_name, last_name, street_address, town, state, email):
        self.first_name = first_name
        self.last_name = last_name
        self.street_address = street_address
        self.town = town
        self.state = state
        self.email = email
    
    def DisplayName(self):
        """This method will print the users first and last name in all caps on one line."""
        self.first_name = self.first_name.upper()
        self.last_name = self.last_name.upper()
        print(f"{self.last_name}, {self.first_name}")
        
    def DisplayAddress(self):
        """This method will print the users address in all caps on a line, and print their
        town and state, also in all caps on a separate line."""
        self.street_address = self.street_address.upper()
        self.town = self.town.upper()
        self.state = self.state.upper()
        print(f"{self.street_address}\n{self.town}, {self.state}")
        
        


option = input("Enter STOP to end. Press any key + ENTER to continue.")



while option != "STOP":
    name = input("Enter your first name: ")
    
    if name == "STOP" or name:
        break


    name_2 = input("Enter your last name: ")
    address = input("Enter your street address: ")
    pueblo = input("Enter your town: ")
    estado = input("Enter your state: ")
    correo = input("Enter your email address: ")
  

    

user = UserInformation(name, name_2, address, pueblo, estado, correo)

users = 0

users += 1

print()

user.DisplayName()
user.DisplayAddress()
print(user.UserInformation)




    
        
    