def sumdigit(n):
    s = 0
    while n > 0:
        r = n % 10
        s = s + r
        n = n // 10

    print("Sum of Digits:", s)

def main():
    num = int(input("Enter number: "))
    sumdigit(num)

if __name__ == "__main__":
    main()