a = (1, 45, 342, 3424, False, 45, "Rohan", "shivam")

print(type(a))
print(a)

# tuple methods
print(a.count(45))     # how many times 45 appears
print(a.index(45))     # first index of 45

# built-in functions that work on tuples
print(len(a))          # total elements

# numeric-only tuple for math functions
nums = (1, 45, 342, 3424, 45)

print(max(nums))       # largest number
print(min(nums))       # smallest number
print(sum(nums))       # sum of elements

# membership test
print("Rohan" in a)    # True
print("Tanmay" in a)   # False

# slicing
print(a[1:5])          # sub-tuple
print(a[::-1])         # reversed tuple

# unpacking
name1, name2 = ("Rohan", "Shivam")
print(name1, name2)

