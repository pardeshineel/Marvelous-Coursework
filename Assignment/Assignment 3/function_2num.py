def multiplication(no1,no2):
    Result=0
    Result=no1*no2
    return Result


def main():
    value1=int(input("Enter number 1:"))
    value2=int(input("Enter number 2:"))

    ans = multiplication(value1, value2)
    print("Multiplication =", ans)


if __name__ =="__main__":
    main()

