divisible= lambda a: "TRUE" if a % 5 == 0 else "FALSE"

def main():
    a = int(input("Enter first number: "))
    print(divisible(a))

if __name__ == "__main__":
    main()