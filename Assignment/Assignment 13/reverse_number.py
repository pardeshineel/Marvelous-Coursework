def reverse(n):
    rev = 0
    while n > 0:
        r = n % 10
        rev = rev * 10 + r
        n = n // 10

    print("Reverse:", rev)

def main():
    num = int(input("Enter number: "))
    reverse(num)

if __name__ == "__main__":
    main()
