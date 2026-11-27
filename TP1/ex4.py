p1=[36.8,37.2,37,36.9]
p2=[37.1,38,37.5,37.3]
s=p1+p2
print(s)
m=sum(s)/len(s)
print("m=",m)
print(max(s))
print(min(s))
for i in s :
    if i>37.5 :
        print(i)
s.sort()
Z=s.copy()
print(Z)