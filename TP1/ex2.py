f=[72,75,80,78,85,90,76,82]
print(f)
f.append(40)
print(f)
f.sort()
print(f)
f.sort(reverse=True)
print(f)
print(f.count(80))
if 90 not in f :
    print("90  n existe pas")
else :
    print("90 existe")
fr=[]
for i in f :
    if i>80 :
        fr.append(i)
print(fr)
moyenne=sum(f)/len(f)
print("la moyenne des frequences est :",moyenne)