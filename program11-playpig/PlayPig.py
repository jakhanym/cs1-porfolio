#PlayPig.py

"""This program is the game of pig where multiple players can compete. A player
 rolls 2 dice and it adds their total. You keep rolling until you get a total 
 of over 100. The sum is added to the players total each time. If the player 
 rolls two sixes, the roll is worth 24 points. If you roll a total of 2 (1 and 
1), game over.You lose if you roll 2 before reaching 100.
The candidate who reaches 100 first wins!"""



import random


def roll_dice():
    die1 = random.randrange(1,7)
    die2 = random.randrange(1,7)
    print(f"You rolled a {die1} and a {die2}. Points earned: {die1 + die2}\n")
    
    if die1 == 1 and die2 == 1:
        print("You rolled a 1 and a 1. You lose!")
        return 0
    
    elif die1 == 6 and die2 == 6:
        points = 24
        print(f"You rolled a {die1} and a {die2}. Double sixes! Points earned: {points}\n")
    
    return die1 + die2

def play_pig():
    total_rolls = [] #empty list
    total = 0
    points = roll_dice()
  
    
    while total < 100:
        
        choice = input("Press ENTER to roll or type STOP: [ENTER]")
        
        
        if choice == "STOP":
            return []
            break
        
        
        elif points == 0:
            return []
        total_rolls.append(points)
        total += points
        print(f"Your total is {total}.")
        
        points = roll_dice()
        
    if total >= 100:
        print(f"Your total is {total}. You reached 100!")
        return total_rolls
        
            
        
            

#main program


print("Welcome to PlayPig!!")


players = int(input("How many players? "))



    
if players < 2:
    print("Error: Invalid input. There must be at least 2 players. Try again!")
    
else:
    


    playing = []
    
    for i in range(players):
        player_name = input(f"Enter player {i + 1} name: ")
        playing.append(player_name)
    
    results = []
    
    for i in playing:
        print(f"\n{i.upper()}, it's your turn!")
        player_results = play_pig()
        results.append(player_results)
    
    
    
    print("\nRESULTS:")
    
    for i in range(players):
        if results[i] is None:
            print(f"{playing[i].upper()}: Did not win.")
            
        else:
            print(f"{playing[i].upper()}: {results[i]}")
            
            
    winning_rolls = None
    winners = []
    

    for i in range(players):
        if results[i] is not None:
            number_of_rolls = int(len(results[i]))
            if winning_rolls is None or number_of_rolls < winning_rolls:
                winning_rolls = number_of_rolls
                winners = [playing[i].upper()]
            elif number_of_rolls == winning_rolls:
                winners.append(playing[i].upper())
                
    if len(winners) == 0:
        print("No winner.")
    
    elif len(winners) == 1:
        print(f"The winner is {winners[0]} in {winning_rolls} rolls!")
        
    else:
        tie_game = ",".join(winners)
        print(f"Tie game! The winners are {tie_game} in {winning_rolls} rolls!")
    
    
