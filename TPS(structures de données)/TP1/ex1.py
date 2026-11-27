temperateur=[36.8,37.1,37.5,38.2,37.9,37.4]
print(temperateur)
print(temperateur[0],temperateur[5])
print(temperateur[2])
temperateur.append(37.2)
print(temperateur)
temperateur[1]=37.0
print(temperateur)
temperateur.remove(38.2)
print(temperateur)
print(len(temperateur))
moyenne=(sum(temperateur)/len(temperateur))
print("la temperateur moyenne est",moyenne)
print(max(temperateur))
print(min(temperateur))
for t in temperateur:
    if t > 37.5 :
        print(t)
    

    