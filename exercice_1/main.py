from voiture import Voiture
v1 = Voiture("Renault", "Clio", 2019, 45000, 15000)
v2 = Voiture("Peugeot", "208", 2022, 12000, 18000)

v1.parcourir(500)
print(v1.kilometrage)      # 45500
print(v1.estimer_valeur()) # 12725.0

v2.afficher()
# Peugeot 208 (2022) — 12000 km — Valeur : 17400.0€

print(Voiture.nb_voitures) #