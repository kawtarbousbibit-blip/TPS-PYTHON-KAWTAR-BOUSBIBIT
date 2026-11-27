ID = ["EQ001", "EQ002", "EQ003", "EQ002", "EQ004", "EQ001", "EQ005", "EQ003"]
s = set(ID)
print(s)
print(len(s))
print(len(ID), len(s))
for x in s:
    if ID.count(x) > 1:
        print(x)