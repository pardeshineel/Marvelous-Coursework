def count(n):
    c = 0

    while n > 0:
        n = n // 10
        c = c + 1

    print("Count of Digits:", c)

def main():
    num = int(input("Enter number: "))
    count(num)

if __name__ == "__main__":
    main()