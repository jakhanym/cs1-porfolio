#TableAndTriangle.py

numrows= int(input("Enter number of rows: "))
numcols = int(input("Enter number of columns: "))

if numrows <= 1:
    print("Number of rows must be greater than or equal to 0.")

elif numcols >= 80:
    print("Number of columns must be less than or equal to 80.")
elif numcols <= 1:
    print("Number of rows must be greater than or equal to 0.")

elif numrows >= 80:
    print("Number of columns must be less than or equal to 80.")
    
else:
    
    print("The following triangle has", numrows, "rows and", numcols, "columns: \n")


    for counter in range(numrows):  #counter, 0,1,2,..., rows -1
        for counter2 in range(numcols):    #counter = 0,1,2, ......columns
            print("*", end= "")    #print row times
        print()
    
    print("The following triangle has", numrows, "rows: \n")


    for counter in range(numrows):  #counter, 0,1,2,..., rows -1
        for counter2 in range(numrows):    #counter = 0,1,2, ......columns
            print("*", end= "")  
        numrows -=1 #1print row times
        print()
    
    
    

    
