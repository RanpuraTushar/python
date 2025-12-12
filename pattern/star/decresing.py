#decresing pattern
#   * * * *
#   * * *
#   * *
#   *

number=int(input("enter the number :"))

for i in range(number,0,-1):
    print(" *" * i)

#number
#Reverse number triangle pattern
rows = 5
for i in range(rows):                  # loop through rows
    for j in range(rows, i, -1):       # print numbers from 'rows' down to (i+1)
        print(j, end=" ")
    print()