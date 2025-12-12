# 31.Write a Python class to represent a Student with name and marks.
class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

s = Student("Tushar", 90)
print(s.name, s.marks)

# 32.Write a Python class with a method to calculate the area of a rectangle.
class Rectangle:
    def area(self, l, w):
        return l * w

r = Rectangle()
print(r.area(5, 4))

# 33.Write a class to find factorial of a number using method.
class Factorial:
    def find_fact(self, n):
        fact = 1
        for i in range(1, n+1):
            fact *= i
        return fact

f = Factorial()
print(f.find_fact(5))

# 34.Write a class for Bank Account with deposit and withdraw functions.
class Bank:
    def __init__(self, bal=0):
        self.balance = bal

    def deposit(self, amt):
        self.balance += amt

    def withdraw(self, amt):
        if amt <= self.balance:
            self.balance -= amt
        else:
            print("Insufficient Balance")

b = Bank(500)
b.deposit(200)
b.withdraw(300)
print(b.balance)

# 35.Write a class for Employee with methods to calculate salary.
class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def yearly_salary(self):
        return self.salary * 12

e = Employee("Amit", 25000)
print(e.yearly_salary())

# 36.Write a class to demonstrate constructor and destructor.
class Demo:
    def __init__(self):
        print("Constructor called")

    def __del__(self):
        print("Destructor called")

d = Demo()

# 37.Write a class to show inheritance (Parent and Child class).
class Parent:
    def display(self):
        print("Parent class")

class Child(Parent):
    def show(self):
        print("Child class")

c = Child()
c.display()
c.show()

# 38.Write a class to demonstrate method overriding.
class A:
    def show(self):
        print("A")

class B(A):
    def show(self):
        print("B")

b = B()
b.show()

# 39.Write a program to demonstrate operator overloading using __add__.
class Number:
    def __init__(self, value):
        self.value = value

    def __add__(self, other):
        return self.value + other.value

n1 = Number(10)
n2 = Number(20)
print(n1 + n2)

# 40.Write a program to create multiple objects of a class and access their data.
class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

s1 = Student("Amit", 90)
s2 = Student("Ravi", 85)

print(s1.name, s1.marks)
print(s2.name, s2.marks)
