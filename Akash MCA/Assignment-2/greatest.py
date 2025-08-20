#find the greatest of three numbers

x = int(input("Enter 1st Number: "))
y = int(input("Enter 2nd Number: "))
z = int(input("Enter 3rd Number: "))

if(x>y and x>z):
    print(f"{x} is Greatest")
elif(y>x and y>z):
    print(f"{y} is Greatest")
else:
    print(f"{z} is Greatest")