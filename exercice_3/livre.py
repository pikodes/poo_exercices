class Livre:
      def __init__(self,titre,auteur,isbn,nb_pages,disponible):
            self.titre=titre
            self.auteur=auteur
            self.isbn=isbn
            self.nb_pages=nb_pages
            self.disponible=True

      def afficher(self):
            print(f"le titre:{self.titre}|auteur:{self.auteur}|status:{self.disponible}|nombre de pages:{self.nb_pages}")


            