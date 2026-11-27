patients = {
    "P001": {"nom": "Ahmed", "age": 25, "temperature": 37.1},
    "P002": {"nom": "Sara", "age": 30, "temperature": 36.8},
    "P003": {"nom": "Youssef", "age": 40, "temperature": 37.5}
}
for k, v in patients.items():
    print(k, v)
print(patients["P002"]["nom"])
print(patients["P003"]["temperature"])
patients["P004"] = {"nom": "Ali", "age": 22, "temperature": 37.2}
patients["P001"]["age"] = 26
moy = sum(p["temperature"] for p in patients.values()) / len(patients)
print(moy)
for p in patients.values():
    if p["temperature"] > 37.0:
        print(p["nom"])

print(len(patients))