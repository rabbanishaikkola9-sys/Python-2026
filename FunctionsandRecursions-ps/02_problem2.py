# converting fahrenheit to celsius
def ftoc(f):
        c=5*(f-32)/9
        return c
f=int(input('Enter the temperature in F: '))
c=ftoc(f)
print(f"The temperature in celsius is :{c}°C")
# converting celsius to fahrenheit
def ctof(c):
        f=c*(9/5)+32
        return f
c=int(input('Enter the temperature in C: '))
f=ctof(c)
print(f"The temperature in celsius is :{f}°F")

'''
Output-1:
Enter the temperature in F: 212
The temperature in celsius is :100.0°C
Enter the temperature in C: 100
The temperature in celsius is :212.0°F
Output-2:
Enter the temperature in F: 32
The temperature in celsius is :0.0°C
Enter the temperature in C: 0
The temperature in celsius is :32.0°F
'''