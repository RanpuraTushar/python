num1=int(input("enter the first number :"))
num2=int(input("enter the second number :"))
num3=int(input("enter the third number :"))
num4=int(input("enter the fourth number :"))
num5=int(input("enter the fifth number :"))

if  num1<num2 and num1<num3 and num1<num4 and num1<num5:
    print("smallwst number:",num1)
elif num2<num1 and num2<num3 and num2<num4 and num2<num5:
    print("samllest  number:",num2)
elif num3<num1 and num3< num2 and num3<num4 and num3<num5:
    print("samllest  number:",num3)
elif num3<num1 and num3<num2 and num3<num4 and num3<num5:
    print("samllest  number:",num4)
else:
    print("samllest  number:",num5)