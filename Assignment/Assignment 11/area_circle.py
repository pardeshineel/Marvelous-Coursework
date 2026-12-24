def Circle(r):
    a=3.14*r*r
    return a

def main():
    radius=float(input("Enter Radius: "))
    answer=Circle(radius)
    print("The area is",answer)

if __name__=="__main__":
    main()