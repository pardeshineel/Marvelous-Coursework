def Reverse(n):
    for i in range(n, 0, -1):
        print(i, end=" ")

def main():
    num = int(input("Enter a number: "))
    Reverse(num)

main()
