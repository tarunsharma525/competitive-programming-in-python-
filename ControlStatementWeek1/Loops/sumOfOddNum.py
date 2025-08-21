num = int(input("Enter the number: "))
i = 1
sum = 0
while(num>=i):
    if(i%2!=0):
        sum+=i
    i+=1
print(sum)