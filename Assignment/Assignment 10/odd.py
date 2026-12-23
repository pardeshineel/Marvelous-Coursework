
def odd(value1):
    for n in range(1, value1 + 1):
        if n % 2 != 0:
            print(n)

def main():
    Num = int(input("Enter your number: "))
    odd(Num)

if __name__ == "__main__":
    main()
