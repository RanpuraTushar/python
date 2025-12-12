num1=int(input("enter the number1:"))
num2=int(input("enter the number2:"))
num3=int(input("enter the number3:"))
num4=int(input(" enter the number4:"))
num5=int(input("enter the number5:"))



if num1>num2 and num1>num3 and num1>num4 and num1>num5:
   print("largest number:",num1)
elif num2>num1 and num2>num3 and num2>num4 and num2>num5:
    print("largest number:",num2)
elif num3>num1 and num3>num2 and num3>num4 and num3>num5:
    print("largest number:",num3)
elif num4>num1 and num4>num2 and num4>num3 and num4>num5:
    print("largest number:",num4)
else:
    print("largest  number:",num5)

