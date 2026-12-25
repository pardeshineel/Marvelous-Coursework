even = lambda a: "TRUE" if a % 2== 0 else "FALSE"

def main():
    a = int(input("Enter first number: "))
    print(even(a))

if __name__ == "__main__":
    main()