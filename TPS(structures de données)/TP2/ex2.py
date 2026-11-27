resultat = ("ECG001", "Patient A", 78, "Normal")
a, b, c, d = resultat
print(a, b, c, d)
c, d = d, c
c, d = d, c
t2 = (a, c, d)
t3 = t2 + ("27/11/2026",)
print(t3)