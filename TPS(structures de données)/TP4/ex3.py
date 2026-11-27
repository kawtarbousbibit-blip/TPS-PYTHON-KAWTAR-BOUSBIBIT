constantes = {
    "temperature": 37.2,
    "frequence_cardiaque": 78,
    "frequence_respiratoire": 16,
    "saturation_oxygene": 98
}
print(constantes)
print(constantes["temperature"])
constantes["frequence_cardiaque"] = 82
constantes["pression_arterielle"] = 120
for k, v in constantes.items():
    print(k, v)
vals = list(constantes.values())
print(sum(vals) / len(vals))
print(list(constantes.keys()))