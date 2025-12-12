from enum import unique

num1=int(input("enter the number1:"))
num2=int(input("enter the number2:"))
num3=int(input("enter the number3:"))
num4=int(input("enter the number4:"))
num5=int(input("enter the number5:"))

numbers=[num1,num2,num3,num4,num5]

unique_list=list(set(numbers))
print("list without duplicate :",unique_list)