#PayCheck.py


"""This program will inform the user the number of hours worked in 
a week, their hourly rate, and estimated pay."""

hours = float(input("How many hours did you work this week?"))
rate = float(input("What is your hour rate?"))




if hours < 0:
    print("Error: You cannot enter a negative number.")
    
if rate < 0:
    print("Error: You cannot enter a negative number.")
    
if rate >= 0: 

    if hours >= 0: 
        pay = hours * rate
        if hours <= 40:
            print("Your paycheck before duductions will be:", pay)
    
        if hours > 40:
            pay = (40 * rate) + (rate * 1.5) * (hours - 40)
            print("Your paycheck before duductions will be:", pay)