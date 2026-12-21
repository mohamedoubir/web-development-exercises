from livre import Livre
from magazine import Magazine
from document_audiovisuel import DocumentAudiovisuel


if __name__ == "__main__":
    livre = Livre("Le Petit Prince", "Antoine de Saint-Exupery", 1943, "978-2-07-061275-8")
    magazine = Magazine("National Geographic", "National Geographic Society", 2024, 275)
    dvd = DocumentAudiovisuel("Inception", "Christopher Nolan", 2010, 148)

    print("--- Informations des documents ---")
    livre.afficher_infos()
    print()
    magazine.afficher_infos()
    print()
    dvd.afficher_infos()
    print()

    jours = 7
    print(f"--- Frais de retard pour {jours} jours ---")
    print(f"Livre: {livre.calculer_frais_retard(jours):.2f}DH")
    print(f"Magazine: {magazine.calculer_frais_retard(jours):.2f}DH")
    print(f"DVD: {dvd.calculer_frais_retard(jours):.2f}DH")
    print()

    print("--- Polymorphisme ---")
    documents = [livre, magazine, dvd]
    for doc in documents:
        doc.afficher_infos()
        print(f"Frais de retard ({jours} jours): {doc.calculer_frais_retard(jours):.2f}DH")
        print()
