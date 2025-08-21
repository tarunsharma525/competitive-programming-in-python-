num = int(input("Enter the number: "))

rev = 0
while(num>0):
    rev = num%10
    digit = rev
    num = num//10
    print(digit)

