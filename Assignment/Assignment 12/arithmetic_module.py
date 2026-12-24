from arithmetic import *

import arithmetic

def main():
    value1=int(input("Enter first number"))
    value2=int(input("Enter second number"))
   
    Ans=arithmetic.addition(value1,value2)
    print("Addition is :",Ans)


    Ans=arithmetic.substraction(value1,value2)
    print("Substraction is :",Ans)

    Ans=arithmetic.multiplication(value1,value2)
    print("Multiplication is :",Ans)

    Ans=arithmetic.division(value1,value2)
    print("Division is :",Ans)


if __name__ =="__main__":
    main()

    