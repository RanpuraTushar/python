num=int(input("enter the number:"))
if num %2==0 and num%3==0 and num%5==0:
    print("value is 2,3 and 5 to divisible")
elif num%3==0 and num%5==0:
    print("value is 3 and 5 to divisible")
elif num%5==0:
    print("value is 5 to divisible")
else:
    print("value is not divisible")