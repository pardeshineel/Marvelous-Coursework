message=("the sqaure of this number")
def square_root(value1):
    result=value1*value1*value1
    return result
def main():
    No1=int(input("Enter your number : "))
    Ans=square_root(No1)
    print(message,Ans)

if __name__=="__main__":
    main()