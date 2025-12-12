#11.Write a function to add two numbers.
def add(a,b):
    return a+b
print(add(1,2))

#12.Write a function to find factorial of a number.
def factorial(n):
    fact = 1
    for i in range(1, n+1):
        fact *= i
    return fact

print(factorial(5))


#13.Write a function to check if a number is prime.
def is_prime(n):
    if n <= 1:
        return False
    for i in range(2, n):
        if n % i == 0:
            return False
    return True

print(is_prime(13))

#14.Write a function to check whether a string is palindrome.
def is_palindrome(s):
    return s == s[::-1]

print(is_palindrome("madam"))


#15.Write a function to return the maximum of three numbers.
def maximum(a, b, c):
    return max(a, b, c)

print(maximum(10, 20, 5))

#16.Write a function to find sum of all elements in a list.
def list_sum(lst):
    return sum(lst)

print(list_sum([1, 2, 3, 4]))

#17.Write a function to count vowels in a string.
def count_vowels(s):
    vowels = "aeiouAEIOU"
    return sum(1 for char in s if char in vowels)

print(count_vowels("Tushar"))

#18.Write a function to calculate the area of a rectangle.
def area(l, w):
    return l * w

print(area(5, 3))

#19.Write a recursive function to find factorial.
def rec_fact(n):
    if n == 0:
        return 1
    return n * rec_fact(n-1)

print(rec_fact(5))

#20.Write a recursive function to calculate Fibonacci numbers.
def fib(n):
    if n <= 1:
        return n
    return fib(n-1) + fib(n-2)

print(fib(6))





