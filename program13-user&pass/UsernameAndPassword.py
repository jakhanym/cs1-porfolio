#UsernameAndPassword.py


"""This program will read a text file of usernames and passwords and then uses 
that database to log in the user."""

usernames_list = []
passwords_list = []
with open("usernamesAndPasswords.txt", mode = "r") as usernamesAndPasswords:
    for record in usernamesAndPasswords:
        usernames, password = record.split()
        usernames_list += [usernames]
        passwords_list += [password]
        
        
user_login = input("Username: ")

if user_login not in usernames_list:
    print(f"{user_login} is not found.")

    
    

passcode = input("Password: ")

if passcode == passwords_list:
    print("Login successful.")
    
if passcode != passwords_list:
    print("Invalid password.")