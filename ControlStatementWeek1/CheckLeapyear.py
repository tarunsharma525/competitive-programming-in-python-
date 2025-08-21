year = int(input("Enter the Year: "))

if(year % 4 == 0 and year %100 != 0 and year % 400 == 0):
    print(year ,"It is a leap year")
else:
    print(year,"is not leap year")
