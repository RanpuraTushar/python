start=int(input("start number: "))
end=int(input("end number: "))

sum_natural = 0

for i in range(start,end+1):
    sum_natural += i

print("sum of natural number:",sum_natural)