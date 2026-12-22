message=("Ouput")
def arithmetic(value1):
    result=value1*value1
    return result
def main():
    No1=int(input("Enter your number : "))
    Ans=arithmetic(No1)
    print(message,Ans)

if __name__=="__main__":
    main()