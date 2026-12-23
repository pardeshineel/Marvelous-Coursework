
def even(value1):
    for n in range(1, value1+1):
        if value1%2!=0:
            print(n)
        else:
            continue
    

def main():
    Num=int(input("Enter your number: "))
    even(Num)
if __name__ == "__main__":
    main()