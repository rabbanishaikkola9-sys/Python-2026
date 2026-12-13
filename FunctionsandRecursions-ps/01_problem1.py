# 1. Write a program using functions to find greatest of three numbers.
def great(a,b,c):
    if(a>b and a>c):
        return a
    elif(b>a and b>c):
        return b
    else:
        return c
a=int(input("Enter the number1"))
b=int(input("Enter the number2"))
c=int(input("Enter the number3"))
result=great(a,b,c)
print(f"The greatest of the three numbers is {result}")