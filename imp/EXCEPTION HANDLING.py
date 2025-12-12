# 26.Write a program to handle division by zero exception.
try:
    print(10/ 0)
except ZeroDivisionError:
    print("Cannot divide by zero!")

#27.Write a program to handle file not found exception.
try:
    f = open("abc.txt")
except FileNotFoundError:
    print("File not found!")

# 28.Write a program to use try-except-finally block.
try:
    x = 10 / 2
except:
    print("Error occurred")
finally:
    print("This block always runs")

# 29.Write a program to raise and handle a custom exception.
class MyError(Exception):
    pass

try:
    raise MyError("Custom exception occurred")
except MyError as e:
    print(e)

# 30.Write a program to handle multiple exceptions in one block.
try:
    a = int("abc")
    b = 10 / 0
except (ValueError, ZeroDivisionError) as e:
    print("Error:", e)
