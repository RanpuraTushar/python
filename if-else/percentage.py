s1=int(input("enter marks for english:"))
s2=int(input("enter marks for maths:"))
s3=int(input("enter marks for gujrati:"))

total=s1+s2+s3
print("total marks:",total)
percentage=total/3
print("percentage:",percentage)

if percentage>=60:
    print("you are eligible for admission")
else:
    print("you are  not eligible for admission")