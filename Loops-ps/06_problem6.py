n=int(input("Enter the number that you wanna find the factorial"))
f=1
for i in range(1,n+1):
    if(n==0 and n==1):
        f=1
    else:
        f=f*i
print(f)
    