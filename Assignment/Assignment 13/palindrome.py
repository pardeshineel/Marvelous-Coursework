def palindrome(n):
    temp = n
    rev = 0
    while n > 0:
        r = n % 10
        rev = rev * 10 + r
        n = n // 10

    if temp == rev:
        print("Palindrome")
    else:
        print("Not Palindrome")

def main():
    num = int(input("Enter number: "))
    palindrome(num)

if __name__ == "__main__":
    main()