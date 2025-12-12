temp=float(input("enter temperature :"))

if temp<=0:
    print("frezzing")
elif temp <=20:
    print("cold")
elif temp <=30:
    print("warm")
elif temp <=45:
    print("hot")
else:
    print("ok")