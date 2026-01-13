#Arithmetic operations
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

print("Sum =", a + b)
print("Difference =", a - b)
print("Multiply =", a * b)
print("Floor Division =", a // b)
print("Power =", a ** b)
#variable based ( A shopkeeper sells a pen of rupees 15 and a notebookfor rupess 40. Write a python code fOr the total cost of student buys 3 pens and 2 notebooks.)
pen = 15
notebook = 40

total = 3 * pen + 2 * notebook
print("Total cost =", total, "rupees")
# Write a program to calculate the average of 5 numbers entered by user.
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
c = int(input("Enter third number: "))
d = int(input("Enter fourth number: "))
e = int(input("Enter fifth number: "))

average = (a + b + c + d + e) / 5

print("Average =", average)
#write a program that asks for a number and prints its square its cube its squareroot wirh 0.5.
n = float(input("Enter a number: "))

print("Square =", n * n)
print("Cube =", n * n * n)
print("Square root =", n ** 0.5)
#write a program to convert total seconds entered by the user into minutes and seconds.
total_seconds = int(input("Enter total seconds: "))

minutes = total_seconds // 60
seconds = total_seconds % 60

print("Minutes =", minutes)
print("Seconds =", seconds)
#a car travels 120km in 3 hours .write a program to calculate its average speed.
distance = 120
time = 3

average_speed = distance / time

print("Average speed =", average_speed, "km per hour")
#write a program that asks the user for two integer and prints whether the first number is a multiple of the second number .
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

if a % b == 0:
    print("The first number is a multiple of the second number")
else:
    print("The first number is not a multiple of the second number")
#write a program to calculate the simple interest given P,R and T.
P = float(input("Enter Principal: "))
R = float(input("Enter Rate: "))
T = float(input("Enter Time: "))

SI = (P * R * T) / 100

print("Simple Interest =", SI)
#write a program that takes two floating print numbers as input and prints their rounded quotient .
a = float(input("Enter first number: "))
b = float(input("Enter second number: "))

quotient = a // b

print("Quotient using floor division =", int(quotient))
