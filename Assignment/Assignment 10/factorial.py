
def factorial(value1):
    f = 1
    for n in range(1, value1 + 1):
        f = f * n
    return f

def main():
    num=int(input("Enter your number : "))
    answer=factorial(num)
    print("The Factorial is",answer,num)
if __name__ == "__main__":
    main()
