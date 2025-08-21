num1 = int(input("Enter the first number: " ))
num2 = int(input("Enter the second number: " ))
num3 = int(input("Enter the third number: " ))
min = num1
if(num2<num1):
 min = num2
if(num3<num2):
 min = num3

print("Minimum number is: ",min)