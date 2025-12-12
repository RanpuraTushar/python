name=input("enter your name:")
print("your name is:",name)

if name == name[::-1]:
    print(name,"is palindrome")
else:
    print(name,"is not palindrome")