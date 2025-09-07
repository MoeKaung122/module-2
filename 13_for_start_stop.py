n = int(input("Enter your number... "))

for i in range(1,101):
    if(i % 2 == 0):
        if(n == i):
            print("The number is correct")
        else:
            print("wrong number")