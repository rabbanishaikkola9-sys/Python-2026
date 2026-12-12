# *** for n=1
# * * for n=2
# *** for n=3
n=int(input("Enter the number of rows: "))
for i in range(1,n+1):
    if(i==1 or i==n):
        print("*"*(n),end="")
    else:
        print("*",end="")
        print(" "*(n-2),end="")
        print("*",end="")
    print(" ")
'''
Output:
Enter the number of rows: 7
******* 
*     * 
*     * 
*     * 
*     * 
*     * 
******* 

Enter the number of rows: 3
*** 
* * 
*** 

'''

    