num1 = int(input("Enter the first number: " ))
num2 = int(input("Enter the second number: " ))
num3 = int(input("Enter the third number: " ))
max = num1
if(num2>num1):
 max = num2
if(num3>num2):
 max = num3

print("Maximum number is: ",max)