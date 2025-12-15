# objet Voiture
# c'est une template reutilisable avec les attributes et methodes,
#  self c'est la clé qui va pointé sur l'objet voiture
class Voiture:
    def __init__(self, marque, modele, prix, carburant, nb_portes):
        self.marque = marque
        self.modele = modele
        self.prix = prix
        self.carburant = carburant
        self.nb_portes = nb_portes
    # methodes de classe
    def afficher(self):
        return (f"{self.marque} {self.modele}")


#Exècution du script
if __name__ == "__main__":

# création d'une instance de voiture en utilisant la classe (template) créee plus tôt

    liste_vehicules = [
        Voiture("peugeot", "207", "20000","essence",5),
        Voiture("peugeot", "208", "20000","essence",5),
        Voiture("peugeot", "209", "20000","essence",5)
    ]

    for v in liste_vehicules:
        print(v.afficher())