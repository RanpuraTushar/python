# incresing pattern
#   *
#   * *
#   * * *
#   * * * *

num = int(input("enter the  strat number"))

for i in range(num+1):
    print(" *" * i)


#number
#Print numbers in a triangle, continuing sequence
num = 1
rows = 4
for i in range(1, rows + 1):      # loop for each row
    for j in range(i):            # print i numbers in row
        print(num, end=" ")
        num += 1                  # increase number each time
    print()                       # move to next line

#Print number triangle where each row starts from 1
rows = 4
for i in range(1, rows + 1):
    for j in range(1, i + 1):
        print(j, end=" ")
    print()

#Binary triangle pattern
rows = 4
for i in range(1, rows + 1):       # loop through rows
    for j in range(1, i + 1):      # loop through columns in each row
        # Use (i + j) % 2 to alternate between 0 and 1
        print((i + j) % 2, end=" ")
    print()

#Row-number triangle pattern
rows = 5
for i in range(1, rows + 1):      # loop through rows
    for j in range(i):            # print 'i' times in each row
        print(i, end=" ")
    print()