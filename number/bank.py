balance=int(input("enter your balance:"))
withdraw=int(input("enter your withdraw amount:"))

if balance>withdraw:
    print("you have to withdraw.","new balace :",balance-withdraw)
elif balance<withdraw:
    print("not enough money","please enter more money")
else:
    print("you have to withdraw.","new balace :",balance-withdraw)