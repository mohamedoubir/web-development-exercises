from document import Document


class Livre(Document):
    def __init__(self, titre, auteur, annee_publication, isbn):
        super().__init__(titre, auteur, annee_publication)
        self.isbn = isbn

    def calculer_frais_retard(self, jours_retard):
        return 0.50 * jours_retard
