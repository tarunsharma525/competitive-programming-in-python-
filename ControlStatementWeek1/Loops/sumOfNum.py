num = int(input("Enter the number: "))
sum = 0
while(num>0):
    num = num//10
    sum+=num
print(sum)