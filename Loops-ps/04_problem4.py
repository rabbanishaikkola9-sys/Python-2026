n=int(input("Enter the number that you wanna find out is it prime or not "))
for i in range(2,n):
    if(n%i==0):
        print(f"The {n}is not prime")
        break
else:
    print(f"The {n} is prime")