maths=(int(input("maths marks:")))
science=int(input("science marks:"))
english=int(input("english marks:"))
sanskrit=int(input("sanskrit marks:"))

print("maths:",maths)
print("science:",science)
print("english:",english)
print("sanskrit:",sanskrit)

sum=maths+science+english+sanskrit
print("total marks:",sum)

if sum>=100:
    grade=("grade is :a")
elif sum>=90:
    grade=("grade is :b")
elif sum>=80:
    grade=("grade is :c")
elif sum>=70:
    grade=("grade is :d")
else:
    grade=("grade is :e")


print("grade:",grade)


