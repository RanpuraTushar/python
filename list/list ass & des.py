num1=int(input("enter the number1:"))
num2=int(input("enter the number2:"))
num3=int(input("enter the number3:"))
num4=int(input(" enter the number4:"))
num5=int(input("enter the number5:"))

number=num1,num2,num3,num4,num5
print(number)

#assending number
print("assending number : ",sorted(number))
#desending number
print("desending number : ",sorted(number,reverse=True))