original=int(input("enter original price:"))
sell=int(input("enter selling price:"))

if original<sell:
    print("profit of :",sell-original)
elif original>sell:
    print("loss of :",original-sell)
else:
    print("no profit no loss..")
