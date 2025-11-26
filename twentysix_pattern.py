num=int(input("Enter number of rows:"))

for row in range(num,0,-1):
    for spce in range(1,(num-row)+1):
        print(" ",end=" ")
    for star in range(1,(row*2-1)+1):
        print("*",end=" ")
    print()