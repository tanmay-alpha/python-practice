def greatest(a,b,c):
    if(a>b and a>c):
        return a
    elif(b>a and b>c):
        return b
    else:
        return c
    
a=int(input("enter any number: "))
b=int(input("enter any number: "))
c=int(input("enter any number: "))
print(greatest(a,b,c))

    
