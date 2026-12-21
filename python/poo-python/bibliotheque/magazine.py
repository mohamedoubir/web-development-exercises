from document import Document


class Magazine(Document):
    def __init__(self, titre, auteur, annee_publication, numero_edition):
        super().__init__(titre, auteur, annee_publication)
        self.numero_edition = numero_edition

    def calculer_frais_retard(self, jours_retard):
        return 0.30 * jours_retard
