#Grade Calculator

n = float(input("Enter number of student: "))

if(n>85):
    print("Grade -> A")
elif(n>=75 and n<=85):
    print("Grade -> B")
elif(n>=50 and n<75):
    print("grade -> C")
elif(n>=30 and n<50):
    print("Grade -> D")
elif(n<30):
    print("Fail")

