#LoanPayment.py

"""This program will ask the user for a loan payment/amount, the rate, and loan
 years. Then, it will return heir monthly payment, total spent yaping the loan, 
 and total interest paid to the bank. A table of the loans data of the month 
 number balance, interest payment, principal payment, and remaining balance
 until it is completely paid off."""
 
 
def loan_payment(loan_principal, interest_rate, number_of_years):
     payment_total = (loan_principal * (interest_rate / 12)) / (1 - (1 + interest_rate / 12) ** (-12 * number_of_years))
     return payment_total
 
    
 
    
 #main program
 
loan = float(input("Enter the loan amount: "))
rate = float(input("Enter annual rate as a decimal: "))
years = int(input("Enter the number of years of the loan: "))
 


payment = loan_payment(loan, rate, years)
print(f"The monthly payment will be ${payment:.2f}")


total_over_years = payment * 12 * years
print(f"The total payments over 30 years will be ${total_over_years:.2f}")


total_interest = total_over_years - loan
print(f"The total interest paid over {years} years will be ${total_interest:.2f}\n\n\n")




print("Loan Amorization Table:\n ")

print("Month\t\t\t Interest Payment\t\t\t Principal Payment\t\t\t Remaining Balance\t\t\t")


for month in range(1, (years * 12 + 1)):
    interest_payment = loan * rate * (1 / 12)
    principal_payment = payment - interest_payment
    loan = loan - principal_payment
    print(f"{month} \t\t\t\t\t {interest_payment:.2f}\t\t\t\t\t {principal_payment:.2f}\t\t\t\t\t\t {loan:.2f}")
 