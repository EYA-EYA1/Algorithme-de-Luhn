# ==========================================================
# Projet : Validation d'un Numéro de Carte Bancaire
# Algorithme de Luhn
# Auteur : Étudiant
# Langage : Python
# Description :
# Ce programme vérifie si un numéro de carte est valide
# en utilisant l'algorithme de Luhn.
# ==========================================================


# ----------------------------------------------------------
# Fonction : saisir_interval
# Permet de saisir un entier dans l'intervalle ]x, y[
# ----------------------------------------------------------
def saisir_interval(x, y):
    while True:
        valeur = int(input(f"Entrez une valeur entre {x + 1} et {y - 1} : "))

        if x < valeur < y:
            return valeur

        print(f"Erreur ! La valeur doit être entre {x + 1} et {y - 1}.")


# ----------------------------------------------------------
# Fonction : saisir_numero
# Saisie de la taille N puis des chiffres de la carte
# ----------------------------------------------------------
def saisir_numero():
    n = saisir_interval(8, 16)

    carte = []

    print("\nSaisie du numéro de carte :")

    for i in range(n):
        chiffre = saisir_interval(-1, 10)  # autorise uniquement 0 à 9
        carte.append(chiffre)

    return carte, n


# ----------------------------------------------------------
# Fonction : calculer_luhn
# Calcule la somme selon l'algorithme de Luhn
# ----------------------------------------------------------
def calculer_luhn(carte, n):

    somme = 0

    # Parcours du numéro de droite vers la gauche
    for i in range(n - 1, -1, -1):

        chiffre = carte[i]

        # Position à doubler :
        # on commence par l'avant-dernier chiffre
        if (n - 1 - i) % 2 == 1:

            chiffre *= 2

            # Si le résultat dépasse 9,
            # on additionne ses chiffres
            if chiffre > 9:
                chiffre = chiffre // 10 + chiffre % 10

        somme += chiffre

    return somme


# ----------------------------------------------------------
# Fonction : validity
# Vérifie si la somme est divisible par 10
# ----------------------------------------------------------
def validity(somme):

    if somme % 10 == 0:
        print("Le numéro de carte est VALIDE.")
    else:
        print("Le numéro de carte est INVALIDE.")


# ----------------------------------------------------------
# Programme principal
# ----------------------------------------------------------
def main():

    carte, n = saisir_numero()

    print("\nNuméro de carte :", end=" ")
    for chiffre in carte:
        print(chiffre, end="")

    somme = calculer_luhn(carte, n)

    print("\nSomme de Luhn :", somme)

    validity(somme)


# Lancement du programme
main()