def Numbers(n):
    for i in range(1,n+1):
        print(i,end=" ")

def main():
    num=int(input("Enter a number: "))
    Numbers(num)

if __name__=="__main__":
    main()