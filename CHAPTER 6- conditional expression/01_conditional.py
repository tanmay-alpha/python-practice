age = int(input("Enter your age : "))

# if statement 1:

if(age%2==0):
    print("age is even enter")

# if statement 2:

if(age>=18):

    print("Your age above the age of consent")
    print("Good for you")

elif(age<0):
    print("Invalid age")

else:
    print("Your age below the age of consent")