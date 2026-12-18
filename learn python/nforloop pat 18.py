#Outer loop  → Number of rows

#Inner loop  → Number of columns/items printed in each row

#end=""      → Stay on the same line

#print()     → Move to the next line after one row is complete
for i in range(1,5):
    print()
    for j in range(1,i+1):
        print("*",end="")


for i in range(5, 0, -1):
    print()
    for j in range(1, i + 1):
        print("*", end="")

for i in range(1, 6):                                        
    print(" " * (5 - i), end="")
    for j in range(1, 2 * i):
        print("*", end="")
    print()


for i in range(5, 0, -1):
    print(" " * (5 - i), end="")
    for j in range(1, 2 * i):
        print("*", end="")
    print()