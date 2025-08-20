#Print the first the first n natural number using for loop

n = int(input("Enter positive integer: "))

if(n>0):
    for i in range(1,n+1):
        print(i)
else:
    print("please Enter Positive integer")