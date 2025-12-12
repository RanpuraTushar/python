num=int(input("enter the number: "))

temp=num
reverse=0

while temp > 0:
    digit= temp % 10
    reverse=reverse*10+digit
    temp=temp//10

if num==reverse:
    print(num,"palindrome")
else:
    print(num,"not palindrome")