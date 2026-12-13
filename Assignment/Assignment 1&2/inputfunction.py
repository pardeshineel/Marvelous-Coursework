#we use input() function because to get input fron user if we don't specify the data type before input it will by default consider it a string
Age = input("enter your age:  ")
print(type(Age))
print(Age)
Age= int(Age) #by this we tell python that the data type of given input is integer not a string
print(type(Age))
#after this we can see the change in data type of Age from string to integer