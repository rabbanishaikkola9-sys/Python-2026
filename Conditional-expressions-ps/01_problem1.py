n1=int(input("Enter the number1"))
n2=int(input("Enter the number2"))
n3=int(input("Enter the number3"))
n4=int(input("Enter the number4"))
if(n1>n2 and n1>n3 and n1>n4):
    print(f"The {n1} is the greatest of the four")
elif(n2>n3 and n2>n4):
    print(f"The {n2} is the greatest of the four")
elif(n3>n4):
    print(f"The {n3} is the greatest of the four")
else:
    print(f"{n4} is the greatest of the four numbers")