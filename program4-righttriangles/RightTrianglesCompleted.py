#RightTriangles.py


"""This program will read three integers that the user enters 
and determine whether they can be sides of a right triangle."""


print("Input three positive integers representing sides of a triangle.")

side_a = int(input("Side 1: "))

side_b = int(input("Side 2: "))

side_c = int(input("Side 3: "))

if side_a <= 0:
    print("Error: Side 1 must be positive!")
    
else:
    if side_b <= 0:
        print("Error: Side 2 must be positive!")
    else:
        if side_c <=0:
            print("Error: Side 3 must be positive!")
            
        else:
            if side_a >= side_b and side_a >= side_c:
                if side_b ** 2 + side_c ** 2 == side_a ** 2:
                    print(side_a, side_b, "and", side_c, "could be sides of a triangle.")
                else:
                    print(side_a, side_b, "and", side_c, "could not be sides of a triangle.")
                
            if side_b >= side_a and side_b >= side_c:
                if side_a ** 2 + side_c ** 2 == side_b ** 2:
                    print(side_a, side_b, "and", side_c, "could be sides of a triangle.")
                else:
                    print(side_a, side_b, "and", side_c, "could not be sides of a triangle.")
                    
            if side_c >= side_b and side_c >= side_a:
                if side_a ** 2 + side_b ** 2 == side_c ** 2:
                    print(side_a, side_b, "and", side_c, "could be sides of a triangle.")
                else:
                    print(side_a, side_b, "and", side_c, "could not be sides of a triangle.")
                if side_a ** 2 + side_b ** 2 == side_c ** 2:
                    print(side_a, side_b, "and", side_c, "could be sides of a triangle.")
                else:
                    print(side_a, side_b, "and", side_c, "could not be sides of a triangle.")