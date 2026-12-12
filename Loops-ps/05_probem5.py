# Using while loop to find the sum of n numbers
n=int(input("Enter the number : "))
sum=0
i=1
while(i<=n):
    sum+=i
    i+=1
print(sum)
# Using for loop
result=0
for i in range(1,n+1):
    result+=i
print(result)