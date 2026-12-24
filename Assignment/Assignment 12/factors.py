
def factors(value1):
    f = 1
    for n in range(1, value1 + 1):
        if n % 1==0:
            print(n,end=" ")
def main():
    num=int(input("Enter your number : "))


    print("The Factors are",)
    factors(num)
if __name__ == "__main__":
    main()
