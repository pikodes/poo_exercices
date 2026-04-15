class CompteBancaire:

      taux_interet=0.02
      historique=[]

      def __init__(self,titulaire,solde,decouvert_autorise):
            self.titulaire=titulaire
            self.solde=solde
            self.decouvert_autorise=0

      def deposer(self,montant):
            self.solde+=montant
            CompteBancaire.historique.append(montant|self.solde)
      def retirer(self,montant):
            if self.solde-montant >=-self.decouvert_autorise:
                  self.solde-=montant
                  return print("l'operation réussit")
            else:
                  return  print("operation refusée")
            
      def  virement(self,autre_compte,montant):
            if self.solde>montant:
                  autre_compte.deposer(montant)
                  CompteBancaire.historique.append(montant)
                  self.solde-=montant
            else:
                  return print("solde insuffissant")      

      def afficher_historique(self):
            for i in CompteBancaire.historique:
                  print(f"{i}")      
      def appliquer_interets(self):
            if self.solde>0:
                  self.solde=self.solde+self.solde*CompteBancaire.taux_interet
            else:
                  return None
                