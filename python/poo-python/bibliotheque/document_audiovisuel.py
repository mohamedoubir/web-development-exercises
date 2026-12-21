from document import Document


class DocumentAudiovisuel(Document):
    def __init__(self, titre, auteur, annee_publication, duree_minutes):
        super().__init__(titre, auteur, annee_publication)
        self.duree_minutes = duree_minutes

    def calculer_frais_retard(self, jours_retard):
        return 1.00 * jours_retard
