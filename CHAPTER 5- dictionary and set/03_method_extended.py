marks = {
    "tanmay": 100,
    "shivam": 89,
    "harry": 99
}

print(marks, type(marks))

# access value
print(marks["harry"])

# dictionary views
print(marks.items())
print(marks.keys())
print(marks.values())

# update / add values
marks.update({"harry": 89, "renuka": 100})
print(marks)

# get() – safe access
print(marks.get("tanmay"))
print(marks.get("unknown"))        # None (no error)

# pop() – remove and return value
removed = marks.pop("shivam")
print(removed)
print(marks)

# popitem() – removes last inserted pair
last = marks.popitem()
print(last)
print(marks)

# setdefault() – get or insert
marks.setdefault("amit", 75)
print(marks)

# clear()
marks.clear()
print(marks)
