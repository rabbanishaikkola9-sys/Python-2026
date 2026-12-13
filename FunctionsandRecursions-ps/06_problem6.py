def inchtocm(inches):
    centimeters = inches * 2.54  
    return centimeters
    
inches=int(input("Enter the inch value"))
centimeter=inchtocm(inches)
print(f"The {inches} Inches in Centimeter is {centimeter}")