def Addition(Data):
    answer=0
    for i in Data:
        answer=answer+i
    return answer
def main():
    Data=[] 
    answer=0
    Size=int(input("enter the number of element"))

    for i in range(1, Size + 1):
        Data.append(i)

    print("Natural numbers are:", Data)

    answer = Addition(Data)
    print("Addition is:", answer)


if __name__=="__main__":
    main()