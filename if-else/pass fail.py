s1=int(input("enter marks for subject 1:"))
s2=int(input("enter marks for subject 2:"))
s3=int(input("enter marks for subject 3:"))

total=s1+s2+s3
print("total marks:",total)
avg=total/3
print("average marks:",avg)

if avg>=40:
    print("passed")
else :
    print("failed")
