# Write a program to find whether a given username contains less than 10
# characters or not.
uname=input("Enter the username:")
if(len(uname)<10):
    print(f"{uname} contains less than ten characters")
else:
    print(f"{uname} contains more or equal  to ten characters")
