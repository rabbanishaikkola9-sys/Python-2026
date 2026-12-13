# 4. Write a recursive function to calculate the sum of first n natural numbers.
def sum(n):
    if(n==0 or n==1):
        return 1
    else:
        return n+sum(n-1)
n=int(input("Enter the number"))
result=sum(n)
print(result)
'''
Output:
Enter the number10
55

'''
