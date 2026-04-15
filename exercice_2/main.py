from compte import CompteBancaire

c1 = CompteBancaire("Alice", 500, 200) # 200€ de découvert autorisé
c2 = CompteBancaire("Bob", 200,100)

c1.retirer(650)         # Retrait de 650. Nouveau solde : -150
c1.virement(c2, 100)    # Opération refusée (solde -150 - 100 < -200)

c2.virement(c1, 50)     # Bob donne 50 à Alice
print(c1.solde)         # -100
print(c2.solde)         # 150

#c2.afficher_historique()
# Historique du compte de Bob :
#   - 50 | solde : 150