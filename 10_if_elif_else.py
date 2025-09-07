age = int(input("Enter your age.... "))

if(age > 80 and age <= 100):
    print("Child")
elif(age >= 11 and age <= 20):
    print("Teenager")
elif(age >= 21 and age <= 40):
    print("Middle Age")
elif(age >= 41 and age <= 60):
    print("Adult")
elif(age >= 61 and age <= 80):
    print("Old")
elif(age >= 81 and age <= 100):
    print("Very Old")
else:
    print("Invalid age")