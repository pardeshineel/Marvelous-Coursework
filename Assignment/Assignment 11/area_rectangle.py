def area(len,width):
    area=0
    area=len*width
    return area
def main():
    length=int(input("enter the length: "))
    width=int(input("enter the width: "))
    
    answer=area(length,width)    
    print("The area is",answer)

if __name__=="__main__":
    main()