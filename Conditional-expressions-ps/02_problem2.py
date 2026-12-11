marks1=int(input("Enter the marks 1"))
marks2=int(input("Enter the marks 2"))
marks3=int(input("Enter the marks 3"))
#  Check for total percentage 
total_percentage=(marks1+marks2+marks3)/(300)*(100)
print(total_percentage)
# Now compare the individul marks and also compare it with with total percentage by using 'and'
if(total_percentage>=40 and marks1>=33 and marks2>=33 and marks3>=33):
    print("You are pass ",total_percentage)
else:
    print("You failed better luck next time ",total_percentage)