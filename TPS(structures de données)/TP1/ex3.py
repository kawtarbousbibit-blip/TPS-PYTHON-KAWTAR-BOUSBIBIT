e=["ECG","IRM","scanner","Echographe","Moniteur multiparametrique"]
print(e)
e.append("defibrillateur")
print(e)
e.remove("scanner")
print(e)
if "ECG" not in e :
    print("ECG n existe pas")
else :
    print("ECG existe ")
    
for i in e :
    if len(i)>8 :
        print(i,end=" ")
print()
print("le nombre totale est :",len(e))
Z=e.copy()
print("Z=",Z," ","e=",e)

