Num1=float(input("Enter 1st number: "))
Num2=float(input("Enter 2nd number: "))
Num3=float(input("Enter 3rd number: "))
if(Num1>Num2):
    if(Num1>Num3):
        print(Num1,"is the greatest one")
    elif(Num1 == Num3):
        print(Num1,"&",Num3,"is the greatest one")
    else:
        print(Num3,"is the greatest one")
elif(Num1>Num2):
    if(Num2>Num3):
        print(Num2,"is the greatest one")
    elif(Num2 == Num3):
        print(Num2,"&",Num3,"is the greatest one")
    else:
        print(Num3,"is the greatest one")
