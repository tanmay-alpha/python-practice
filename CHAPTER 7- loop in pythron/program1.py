# CODE IN FOR LOOP 
n = int(input("Enter any no. to print table: "))

for i in range(1,11):
    print(f"{n} X {i} = {n*i}")

# CODE IN WHILE LOOP

n = int(input("Enter any no.: "))
i=0
while(i<11):
    print(f"{n} X {i} = {n*i}")
    i+=1

# TABLE IN REVERSE ORDER TO PRINT
n=int(input("Enter any no."))
for i in range(1,11):
    print(f"{n} X {11-i} = {n*(11-i)}")
