num1 = int(input("Enter the number1: "))
num2 = int(input("Enter the number2: "))
num3 = int(input("Enter the number3: "))
num4 = int(input("Enter the number4: "))
num5 = int(input("Enter the number5: "))
num6 = int(input("Enter the number6 (element to count): "))

# Store first five numbers in a list
numbers = [num1, num2, num3, num4, num5]

# Count occurrence of num6
print("Occurrence of", num6, "=", numbers.count(num6))
