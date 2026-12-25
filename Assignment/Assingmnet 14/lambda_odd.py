even = lambda a: "Number is Odd" if a % 2 != 0 else "Number is Even"

def main():
    a = int(input("Enter first number: "))
    print(even(a))

if __name__ == "__main__":
    main()