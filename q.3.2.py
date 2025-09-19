def opration():
    if opra == '+' :
        print(num1 + num2)
    elif opra == '-' :
        print(num1-num2)
    elif opra == '*' :
        print(num1*num2)
    elif opra == '/' :
        print(num1 / num2)
    else :
        print("Dont have an opreation ")
num1 = int(input("Enter The firdt numper = "))
opra = input("Enter the operation : ")
num2 = int(input("Enter the secound numper = "))
opration()