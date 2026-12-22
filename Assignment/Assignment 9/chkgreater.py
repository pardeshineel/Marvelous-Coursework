def check_greater(value1,value2):
    if value1>value2:
        return value1
    else:
        return value2
def main():
    no1=int(input("Enter your no 1: "))
    no2=int(input("Enter your no 2: "))

    ans=check_greater(no1,no2)
    print("The greater number is",ans)
    
if __name__=="__main__":
    main()