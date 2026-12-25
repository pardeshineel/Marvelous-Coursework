def Grade(marks):
    if marks>=75:
        return "Distinction"
    elif marks>=60:
        return "First Class"
    elif marks>=50:
        return "Second Class"
    elif marks>=35:
        return "Satisfactory"
    else:
        return "Fail"

def main():
    marks=int(input("Enter Marks: "))
    answer=Grade(marks)
    print("The Grade is:",answer)

if __name__=="__main__":
    main()