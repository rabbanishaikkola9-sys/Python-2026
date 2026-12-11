# Write a program which finds out whether a given name is present in a list or not.
li=[1,2,3,"rabbani",True,None]
n=input("Enter the name of yours: ")
if(n in li):
    print(f"{n} you are present")
else:
    print(f"{n} you are absent ")