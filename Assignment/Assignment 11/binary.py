def Binary(n):
    b=bin(n)
    return b[2:]

def main():
    num=int(input("Enter Number: "))
    answer=Binary(num)
    print("The Binary is:",answer)

if __name__=="__main__":
    main()