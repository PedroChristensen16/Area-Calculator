# Project - Area Calculator
# Pedro Christensen - Viviperdo - 03/08/2025

import math

i = 0
while i == 0:
    print("================== \nArea Calculator 📐\n==================\n") #Program name

    print("1) Triangle\n2) Rectangle\n3) Sqare\n4) Circle\n5) Quit\n") #Menu

    a = int(input("\nWhich shape: ")) #Logic variable
    
    if a == 1: #Triangle
        x = int(input("\nBase: "))
        y = int(input("Height: "))
        area = (x * y)/2
        print("\n\nThe area is", area)
    
    elif a == 2: #Rectangle
        x = int(input("\nBase: "))
        y = int(input("Height: "))
        area = x * y
        print("\n\nThe area is", area)
    
    elif a == 3: #Square
        x = int(input("\nSide: "))
        area = x ** 2
        print("\n\nThe area is", area)
    
    elif a == 4: #Circle
        x = int(input("\nRadius: "))
        area = math.pi * (x**2)
        print("\n\nThe area is", area,"\n")
    
    elif a == 5: #Quit
        i = 1
    
    else: #Other number
        print("\nWrong option, try agin\n")

#End