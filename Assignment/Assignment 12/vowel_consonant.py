def check(ch):
    if ch in "aeiouAEIOU":
        return "vowel"
    else:
        return "consonent"

def main():
    ch=input("enter your character: ")
    
    answer=check(ch)
    print("The given character is :",answer)

if __name__=="__main__":
    main()