# Création d'une classe qui est un template d'objet
class Vetement :
    def __init__(self,taille, couleur, prix, matiere, marque ):
        self.taille = taille
        self.couleur = couleur
        self.prix = prix
        self.matiere = matiere
        self.marque = matiere

    # Methode de classe (fontion)
    def afficher(self):
        return(f"{self.taille} {self.couleur}")
    
# Exécution du script
if __name__ == "__main__" :

    # On crée une instance utilisant le template (classe)
    stock_vetements = [
        Vetement(40, "bleu",50, "laine", None),
        Vetement(34, "vert",10, "laine", None)
    ]
    
    # On affiche en utilisant la méthode afficher()
    print(stock_vetements[1].afficher())

    for fringue in stock_vetements :
        print(fringue.afficher())