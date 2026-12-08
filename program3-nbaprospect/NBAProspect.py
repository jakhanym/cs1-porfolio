#NBAProspects.py


"""This program will ask the user their player position: guard, forward, or 
center; Then, collect statistics on them to determine their scouting result."""


print("Welcome to the NBA Draft Evaluator!")


player = input("Enter the player's position: ")


if player == "guard":
    points = float(input("Enter points per game: "))
    assists = float(input("Enter assists per game: "))
    percentage = float(input("Enter three-point percentage: "))

    if points >= 18:
        
        if assists >= 6:
            
            if percentage >= 38:
            
                print("SCOUTING RESULT: LOTTERY PICK")
        
    if points >= 18:
        
        if assists >= 6:
            
            if percentage < 38:
            
                print("SCOUTING RESULT: FIRST POINT PROSPECT")
        
    if points >= 18:
            
        if assists < 6:
            
            print("SCORING RESULT: SCORING SPECIALIST")
            
    if points < 18:
            
        if assists >= 7:
                
            print("SCORING RESULT: PASS-FIRST PROSPECT")
                
    if points < 18:
            
        if assists < 7:
                
            print("SCORING RESULT: NEEDS MMORE DEVELOPMENT")
            
if player == "forward":
    points = float(input("Enter points per game: "))
    rebounds = float(input("Enter rebounds per game: "))
    percentage = float(input("Enter field-goal percentage: "))
    
    if points >= 15:
            
        if rebounds >= 7:
            
            if percentage >= 50:
            
                print("SCOUTING RESULT: LOTTERY PICK")
            
            
    if points >= 15:
            
        if rebounds >= 7:
            
            if percentage < 50:
            
                print("SCOUTING RESULT: FIRST-ROUND PROSPECT")
            
    if points >= 15:
            
        if rebounds < 7:
            
            print("SCOUTING RESULT: OFFENSIVE SPECIALIST")
            
    if points < 15:
            
        if rebounds >= 9:
            
            print("SCOUTING RESULT: DEFENSIVE/REBOUNDING PROSPECT")
            
    if points < 15:
            
        if rebounds < 9:
            
            print("SCOUTING RESULT: NEEDS MORE DEVELOPMENT")
            
if player == "center":
    rebounds = float(input("Enter rebounds per game: "))
    blocks = float(input("Enter blocks per game: "))
    percentage = float(input("Enter field-goal percentage: "))
    
    if rebounds >= 10:
        
        if blocks >= 2:
            
            if percentage >= 55:
            
                print("SCOUTING RESULT: LOTTERY PICK")
            
    if rebounds >= 10:
            
        if blocks >= 2:
            
            if percentage < 55:
            
                print("SCOUTING RESULT: FIRST-ROUND PROSPECT")
            
    if rebounds >= 10:
            
        if blocks < 2:
            
            print("SCOUTING RESULT: STRONG REBOUNDING PROSPECT")
            
    if rebounds < 10:
            
        if blocks >= 2.5:
            
            print("SCOUTING RESULT: DEFENSIVE SPECIALIST")
            
    if rebounds < 10:
            
        if blocks < 2.5:
            
            print("SCOUTING RESULT: NEEDS MORE DEVELOPEMENT")
            
    