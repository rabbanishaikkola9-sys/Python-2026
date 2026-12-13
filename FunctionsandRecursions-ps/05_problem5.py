def pattern(n):
    if(n==0):
        return 
    else:
        print("*"*n)
        pattern(n-1)
n=int(input("Enter the number of rows"))
pattern(n)
'''
Output:
Enter the number of rows5
*****
****
***
**
*

'''
# With using only for loop
'''
n=int(input('Enter a value: '))
for i in range(n,0,-1):
  print("*"*i)
Enter a value: 5
*****
****
***
**
*


'''

