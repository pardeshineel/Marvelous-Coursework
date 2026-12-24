def Perfect(n):
    s=0

    for i in range(1,n):
        if n%i==0:
            s=s+i

    if s==n and n>1:
        return "Perfect Number"
    else:
        return "Not a Perfect Number"

def main():
    num=int(input("Enter Number: "))
    answer=Perfect(num)
    print(answer)

if __name__=="__main__":
    main()