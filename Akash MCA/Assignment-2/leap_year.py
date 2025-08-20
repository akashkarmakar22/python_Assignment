#Find the year is leap year or not

n = int(input("Enter any year: "))

if(n % 100 == 0 and n % 400 == 0):
    print(f"{n} is leap year")
elif(n % 4 == 0 and n % 100 != 0):
    print(f"{n} is leap year")
else:
    print(f"{n} is not leap year")