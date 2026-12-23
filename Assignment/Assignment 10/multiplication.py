message="The multiplication table"
def multiple(value1):
    for i in range(1,11):
        print(value1*i)
        
def main():
    Value=int(input("Enter your number : "))

    Ans=multiple(Value) 
print(message)



if __name__=="__main__":
    main()
