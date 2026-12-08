#BeatTheDealer.py


"""This program """


import random


def roll_dice(): #global variable
    die1 = random.randrange(1,7)
    die2 = random.randrange(1,7)
    print(f"You rolled a {die1} and a {die2}")
    return die1 + die2


def player_turn():
    total = 0
    player_total = roll_dice()
    total += player_total
    print(f"Your total is {total}.")
    
    while total <= 21:
       
        option = input("Roll again or stay?\t\t(R/S):")
        

        if option == "S" or option == "s":
            break
        player_total = roll_dice()
        total += player_total
        print(f"Your total is {total}.")
    return total
            
            
def dealer_turn():
    dealer_total = 0
    
    while dealer_total < 17:
        dealer_total += roll_dice()
        print(f"Your total is {dealer_total}.")
        
    return dealer_total
    


#main program
        
print("WELCOME TO BEAT THE DEALER!")
balance = 100
print("Starting balance: $100")


while balance >= 0:
    wager = int(input("Enter your wager: "))
    print("Your turn!")
    
    while wager < 1 or wager > balance:
        print("Invalid input!")
        wager = int(input("Enter your wager: "))
    p_turn = player_turn()
    
    if p_turn > 21:
        balance -= wager
        print(f"BUST! You lose ${wager}\nYour balance: ${balance}")
        
    else:
        print("Dealer turn!")
        d_turn = dealer_turn()
        
        if p_turn == d_turn:
            print(f"It's a tie!\nYour balance: ${balance}")
            
        elif d_turn > 21:
            balance += wager
            print(f"YOU WIN!\nYour balance: ${balance}")
            
        elif d_turn > p_turn:
            balance -= wager
            print(f"You lose ${wager}\nYour balance: ${balance}")
            
        if balance <= 0:
            break
        
        rounda = input("Play another round? (Y/N:")
        if rounda.upper() == "Y":
            balance = balance
            
        elif rounda.upper() == "N":
            break
        
        
        
print("GAME OVER!")
print(f"Final balance: ${balance}")
print("Thanks for playing!")
    

    

    