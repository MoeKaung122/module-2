# def signup(username,password):
#     message = "Account is ready for " + username
#     return message

# username = input("Enter your username ....")
# password = input("Enter your password ....")

# print(signup(username,password))

# def calculator(a,b,c):
#     result = (a+b)*c
#     return result

# a = int(input("Enter number ...."))
# b = int(input("Enter number ...."))
# c = int(input("Enter number ...."))

# print("The result is" ,calculator(a,b,c))
# print("The result is" ,calculator(a=a,b=b,c=c)) tutu bal
# print("The result is" ,calculator(A=a,B=b,c=c)) TypeError: calculator() got an unexpected keyword argument 

    
def login(username,password):
    if username == "admin" and password == "1234":
        return "Login success! Welcome " + username
    else:
        return "Login failed"

username = input("Enter your name ....")
password = input("Enter your password ....")
print(login(username,password))