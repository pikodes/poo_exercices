class Voiture:

      nb_voitures=0

      def __init__(self,marque,modele,annee,kilometrage,prix_neuf):
            self.marque=marque
            self.modele=modele
            self.annee=annee
            self.kilometrage=kilometrage
            self.prix_neuf=prix_neuf
            Voiture.nb_voitures +=1
            pass

      def afficher(self):
            print(f"votre vehicule est de: marque:{self.marque}|modele:{self.modele}|annee:{self.kilometrage}|prix_neuf:{self.prix_neuf}")

      #def 

      def est_recente(self):
            if self.annee>=2025:
                  return True
            else:
                  return False

      def parcourir(self,distance):
            self.kilometrage+=distance

      def estimer_valeur(self):
            a=self.prix_neuf-(self.kilometrage*(0.05)) 
            if a<500:
                  return 500
            else:
               return a
                  
      