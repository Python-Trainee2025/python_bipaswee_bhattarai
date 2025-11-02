#1. Write a program that takes a number n and prints the first n numbers in the Fibonacci sequence. Use both Recursion and regular method.

# using recursion
def recursion(n):
    if n <= 1:
        return n
    else:
        return recursion(n-1) + recursion(n-2)

# Without using recursive
def fibonacci(n):
    a,b = 0,1
    for i in range (n):
        print(a,end=" ")
        a,b=b,a+b

n =int(input("Enter the number of terms : "))
print("Fibonacci series with recursion")
for i in range(n):
    print(recursion(i),end=" ")

print("\nFibonacci series without recursion:")
fibonacci(n)