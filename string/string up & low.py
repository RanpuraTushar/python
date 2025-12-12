#upper case,lower case show
text=input("enter any text:")
print("your name is:",text)

print("text in upper case",text.upper())
print("text in lower case",text.lower())

#upper case ,lower case count

name="Tushar Ranpura"
upper =0
lower =0
for letter in name:
    if letter.isupper():
        upper+=1
    elif letter.islower():
        lower+=1

print("uppercase latters =",upper)
print("lowercase latters =",lower)