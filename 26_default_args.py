def phonecall(name,number="09423434"):
    message = "Calling to " + name
    return message

name = input("Enter name .... ")
phone = input("Enter phone .... ")
print(phonecall(name,phone))