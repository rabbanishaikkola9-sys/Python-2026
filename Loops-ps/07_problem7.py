n=int(input("Enter the number of rows: "))
for i in range(1,n+1):
    print(" "*(n-i),end="")
    print("*"*(2*i-1),end="")
    print("")
    
'''
Output:
Enter the number of rows :5
    * for n=1 4 S
   *** for n=2 3 S
  ***** for n=3 2 S
 ******* for n=4 1 S
********* for n=5 0 S
Where S=space 
'''