#dynamic
"""
number = int(input("Enter a number: "))
for i in range(1,number):
    print(i,end=",")
"""

#static
"""
number=10
for i in range(1,number+1):
    print(i,end=" ")
"""

#skip 1 number

#static
"""
for i in range(1,10,2):
    print(i,end=" ")
"""

#dynamic
num1=int(input("enter starting number: "))
num2=int(input("enter ending number: "))
for i in range(num1,num2+1):
    print(i,end=" ")