def factorial(n):
    if n == 0:
        return 1
    return n * factorial(n-1)
print(factorial(5))
n = input("enter the factorial number:")
print(factorial(int(n)))