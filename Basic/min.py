a=int(input("Enter first number: "))
b=int(input("Enter second number: "))
c=int(input("Enter third number: "))
d=int(input("Enter fouth number: "))
mini1= a if a>b else b
minimum = mini1 if mini1 >c else d
print("Minimum number is: ", minimum)
