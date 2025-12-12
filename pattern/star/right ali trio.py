# Print right-aligned triangle pattern
#        *
#      * *
#    * * *
#  * * * *

rows=int(input("enter a rows number"))

for i in range(1, rows+1):
    print("  " * (rows - i) + "* " * i)
