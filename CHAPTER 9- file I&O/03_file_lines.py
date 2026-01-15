f = open("file.text")

#lines =  f.readlines()
#print(lines,type(lines))

# line1=f.readline()         # to print different line like this
# print(line1,type(line1))   # l1,l2,l3,l4,l5,l6
# line2=f.readline()
# print(line2,type(line2))
# line3=f.readline()
# print(line3,type(line3))
# line4=f.readline()
# print(line4,type(line4))
# line5=f.readline()
# print(line5,type(line5))
# line6=f.readline()
# print(line6,type(line6))

line = f.readline()  # this usig while loop
while(line != ""):
    print(line)
    line = f.readline()
f.close()