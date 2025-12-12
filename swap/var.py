#without another use
"""a=5
b=10

print("before swapping :","a=",a,"b=",b)

a=a+b   # a= 5+10=15
b=a-b   # b= 15-10=5
a=a-b   # a= 15-5=10

print("after swapping : ","a=",a,"b=",b)
"""
#with another use

a = 10
b = 20
print("before swapping :", "a=", a, "b=", b)

c = a
a = b
b = c

print("after swapping :", "a=", a, "b=", b)