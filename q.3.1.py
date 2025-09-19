import sys
balanc = 500
name = input("Enter yor name  : ")
passw = int(input("Enter Your password : "))
if passw == 0000 :
    print("Log in is Succcessfully")
else :
    print("ERORR !!!!!!!!!")
    sys.exit()
print(f"Hellow {name} in our bank ")
def Show_balanc() :
    print(f"Your balance is  {balanc}")
def Deposit():
    global balanc
    depos = int(input("How much do you want to deposit  "))
    while True :
     if depos <= 0 or (balanc+depos) > 2500 :
        print("This amunt is not allowed\nPlease Enter the anount allowed\n")
        depos = int(input("How much do you want to deposit  "))
     else :
        print("Add is Successfully")
        balanc += depos
        break
def Withdraw():
    global balanc
    withd = int(input("How much do you want to withdraw "))
    while True :
     if withd % 5 != 0 or balanc == 0 :
        print("This amunt is not allowed\nPlease Enter the amunt allowed\n")
        withd = int(input("How much do you want to withdraw "))
     else :
        print("Witdraw is Scccessfully")
        balanc -= withd
        break
def Exit():
    print(f"Thank you {name}")
while True :
 print("What the your opareation : ")
 print(" 1 : Show Balanc")
 print(" 2 : Deposit")
 print(" 3 : Whitdraw")
 print(" 4 : Exit")
 opra = int(input("Your opareation is ---> "))
 if opra == 1 :
     Show_balanc()
 elif opra == 2 :
     Deposit()
 elif opra == 3 :
     Withdraw()
 else:
     Exit()
     break