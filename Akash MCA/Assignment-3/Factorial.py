#find factorial of any number

n = int(input("Enter 0 or any positive integer number: "))

fact = 1
i = 1
if n>=1:
    while i <= n:
        fact = fact*i
        i = i+1
    print(f"Factorial of {n} is {fact}")
elif n == 0:
    print("Factorial of 0 is 1")
elif n<0:
    print("please enter positive integer")