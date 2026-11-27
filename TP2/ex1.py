patient = ("P001", "Ahmed", 25, 1.75, 70.5)

print("Tuple complet :", patient)
print("Identifiant :", patient[0])
print("Nom :", patient[1])
print("Âge :", patient[2])
print("Taille :", patient[3], "| Poids :", patient[4])
print("Nombre d'éléments :", len(patient))
print("Ahmed existe ? :", "Ahmed" in patient)
patient=list(patient)
patient[2]=28
patient=tuple(patient)
print(patient)