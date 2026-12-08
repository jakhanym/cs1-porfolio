#BeatConverter.py


"""This program will ask the user for a number they want converted and 
what base they want it converted to."""

def BaseConverter(number, base):
    result = ""
    while number > 0:
        remainder = number % base
        result = str(remainder) + str(result)
        number = number // base
        
    return result


#main

users_number = int(input("What number do you want converted? "))
users_base = int(input("What base do you want it converted to? "))


if users_base < 2 or users_base > 9:
    print("\nError: This program only converts to bases 2, 3, 4, 5, 6, 7 ,8, and 9.")
    
else:
    numberchange = BaseConverter(users_number, users_base)
    print(f"\n{users_number} converted to base {users_base} is: {numberchange}")