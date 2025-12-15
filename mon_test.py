# block fonction


def saluer(nom):
    """Fonction qui salue une personne par son nom."""
    return f"Bonjour, {nom}!"  

def addition(a, b, c):
    """Fonction qui calcule la somme de plusieurs nombres."""
    return a + b + c

# Fonction multlplication
def multipl(a,b):
    return a*b     
   
# Fonction nombre paire ou pas
def paire(nombre_a_verifier):
    """returne que les nombres paire (devise par 2 (% 2 égale 0)) en forme booléen"""
    return nombre_a_verifier % 2 == 0

# Fonction pour compter nombre de voyelles dans un texte (string)
def countVoyelles(texte_a_verifier):
    """returne le nombre de voyelles d'un texte"""

    voyelles = "aeiouyAEIOUY"
    compteur = 0

    for caractere in texte_a_verifier : 
            if caractere in voyelles :
                compteur += 1
    return compteur

# Fonction pour aficher les voyelles d'un texte en forme du tableau
def tab_Voyelles_a_afficher(texte_a_verifier):
    """returne les voyelles d'un texte en forme d'un tableau"""

    voyelles = "aeiouyAEIOUY"
    tab_Voyelles = []
    for caractere in texte_a_verifier : 
            if caractere in voyelles :
                tab_Voyelles.append(caractere)
    return tab_Voyelles

#Fonction age majeur ou mineur
def majeur(age) :
    """returne TRUE si l'age égale ou superieur à 18"""
    return age >= 18

#Fonction pour admettre les étidiant avec moyenne sperieur à 10
def admission(moyenne_etudiant):
    """returne TRUE si la moyenne de l'étudiant est supèrieur ou égale 10"""
    return moyenne_etudiant >= 10



# block d'execution
if __name__ == "__main__":

    phrase = "Ceci est une phrase AVEC DES MAJUSCULES"

    voyelles2 = "aeiouyAEIOUY"
    espace = " "
    compteur = 0
    compteur2 = 0
    compteur3 = 0

    for symbole in phrase : 
         if symbole in voyelles2 :
            compteur += 1
         elif symbole == espace :
            compteur2 += 1
         else :
            compteur3 += 1
              

    print(f"\n")
    print(f"il y a {compteur} voyelles dans la phrase \"{phrase}\"")
    print(f"il y a {compteur2} espaces dans la phrase \"{phrase}\"")
    print(f"il y a {compteur3} consonnes dans la phrase \"{phrase}\"")
    print(f"Totale {len(phrase)} symboles dans la phrase \"{phrase}\"")
    print(f"\n")

"""
    # créeation tableau
    tab = [4,6,9,35,21]
    #      0 1 2 3  4
    print(f"\n")
    print(tab)
    print(tab[3])
    print(f"\n")
    i=0
    for compteur in tab:
        print(f"case de tableau {i} contien {compteur}")
        i += 1

    print(f"\n")
    
    eleves = ["Mel","JL","Bré","Mar"]
    print(eleves[1]) # en js console.log(eleves[1];)

    for i in eleves:
        print(i)

    print(f"\n")

    chainecarc = "coucou tous les eveleves"
    print(chainecarc)
    print(chainecarc[5])

    for lettre in chainecarc:
        print(lettre)





    moyenne_etudiant = 9
    if admission(moyenne_etudiant):
        print(f"admis, avec la moyenne = {moyenne_etudiant}")
    else:
        print(f"pas d'admission, avec la moyenne = {moyenne_etudiant}")

    age=19
    if majeur(age):
         print(f"cette personne est majeur - {age}")
    else:
         print(f"cette personne est mineur - {age}")

    texte_a_verifie = "Quand reverai je mon petite village"
    
    print(f" le nombre de voyelles sur \"{texte_a_verifie}\" est {countVoyelles(texte_a_verifie)}")
    print(f"{tab_Voyelles_a_afficher(texte_a_verifie)}")


    prenom  = "Katia"
    print(saluer(prenom))

    result_sum = addition(5,10,15)
    print(f"La somme de 2 chiffres est: {result_sum}")

    x = 7
    y = 8
    result_mlt = multipl(x,y)
    print(f"Multiplication est {result_mlt}")

    nombre_a_verifier = 152
    if paire(nombre_a_verifier) : 
        print(f"Nompre est paire : {nombre_a_verifier}")
    else :
        print(f"Nompre est impaire : {nombre_a_verifier}")

"""

