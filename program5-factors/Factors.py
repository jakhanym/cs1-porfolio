#Factors.py

"""This program will ask the user for a beginning integer and give the user the factors of that number."""


start = int(input("Enter starting number: "))

incr = int(input("Enter increment: "))

numrows = int(input("Enter number of rows: "))

print("Number \t Factors")


row = 0

while row < numrows:
    number = start + row * incr
    print(number, " \t", end= "")
    factor = 1
    while factor <= number:
        if number % factor == 0:
           print(factor, " \t", end= "    ")
        factor= factor + 1
       
    number = number + incr
    row = row + 1