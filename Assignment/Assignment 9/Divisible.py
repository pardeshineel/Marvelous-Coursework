
def divisible(Value):
    if Value%3==0 and Value%5==0:
        print("Divisible")
    else:
        print("Not divisible")
def main():
    Num=int(input("Enter the Number:"))

    Ans=divisible(Num)
    
if __name__=="__main__":
    main()