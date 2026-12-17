num=[2,5,3,4,7,6,8,3,9,4]
count=0
for even in num:
    if even%2==0:
        count+=1
        print("EVEN NUMBERS!:",even)
print("EVEN NUMBERS!!!:",count)