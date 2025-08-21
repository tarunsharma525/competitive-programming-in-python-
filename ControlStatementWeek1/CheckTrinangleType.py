A = int(input("Enter the first side: "))
B = int(input("Enter the second side: "))
C = int(input("Enter the third side: "))

if(A == 90 or B == 90 or C==90):
    print("It is a right triangle")
elif(A or B or C >90):
    print("It is a obtuse triangle")
elif(A or B or C < 90):
    print("It is a acute triangle")
        



 