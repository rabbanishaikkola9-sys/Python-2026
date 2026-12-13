'''
factorial(1)=1
factorial(2)=2 x 1
factorial(3)= 3 x 2 x 1
factorial(4)= 4 X 3 x 2 x 1
factorial(5)=5 X 4 X 3 x 2 x 1
factorial(n)=n X (n-1) .......X 3 x 2 x 1
factorial(n)=n x factorial(n-1)
'''
def f(n):
    if(n==0 or n==1):
        return 1
    else:
        return n*f(n-1)
n=int(input("Enter the number"))
print(f(n))
