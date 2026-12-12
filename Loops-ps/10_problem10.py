# To print the multiplication of the table using for loop
n=int(input("Enter the number that you wanna multiply"))
for i in range(1,11):
    print(f"{n} X {11-i} = {(n*(11-i))}")
    
# 1   10
# 2   9
# 3   8
# 4   7
# 5   6
# 6   5
# 7   4
# 8   3
# 9   2
# 10  1    NOTE: Sum of those two numbers is 11 so change it 


'''
Output:

5 X 10 = 50
5 X 9 = 45
5 X 8 = 40
5 X 7 = 35
5 X 6 = 30
5 X 5 = 25
5 X 4 = 20
5 X 3 = 15
5 X 2 = 10
5 X 1 = 5

'''