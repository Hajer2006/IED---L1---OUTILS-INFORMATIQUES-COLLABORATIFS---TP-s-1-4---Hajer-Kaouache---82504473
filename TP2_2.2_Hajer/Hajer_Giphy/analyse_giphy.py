# *******************************************************
# Nom ......... : analyse_giphy.py
# Rôle ........ : Récupérer et afficher des GIFs depuis l’API Giphy
# Auteur ...... : Hajer Kaouache 
# Version ..... : V0.1 du 30/04/2026
# Licence ..... : réalisé dans le cadre du cours de TP API (Chapitre 2)
# Compilation  : Aucune (Langage interprété Python 3)
# Usage ....... : python analyse_giphy.py
# *******************************************************

import requests
import matplotlib.pyplot as plt

# Clé API Giphy 
API_KEY = "CykZ6dxpNScpUhtuKsYzsf240LoquDkH"

# URL de l'API
URL = "https://api.giphy.com/v1/gifs/search"

# Mots-clés classés par catégories
mots_cles = {
    "positif": [
        "happy work",
        "good job team",
        "nice work",
        "success work",
        "promotion work",
        "teamwork",
        "office celebration"
    ],
    "negatif": [
        "stress work",
        "burnout work",
        "tired work",
        "overworked",
        "exhausted work",
        "angry at work",
        "work frustration"
    ]
}

# Dictionnaire pour stocker les résultats
resultats = {
    "positif": 0,
    "negatif": 0
}

# Fonction qui récupère le nombre total de GIFs pour un mot-clé donné
def get_total_count(mot_cle):

    # Paramètres envoyés à l’API Giphy 
    params = {
        "api_key": API_KEY,
        "q": mot_cle,
        "limit": 1,
        "rating": "g"
    }

    try:

        # Envoi de la requête à l’API et conversion en JSON
        response = requests.get(URL, params=params).json()

        # Vérification de la présence des données de pagination
        if "pagination" in response:

            # Retourne le nombre total de GIFs trouvés
            return response["pagination"]["total_count"]

        else:

            return 0

    except Exception:

        # En cas d’erreur (connexion ou API), on retourne 0
        return 0

# Collecte des données
print("Collecte des données en cours...")

for categorie in mots_cles:
    print("")
    print(f"Collecte pour la catégorie {categorie}")

    for mot in mots_cles[categorie]:
        total = get_total_count(mot)
        print(f"{mot} : {total} GIFs")
        resultats[categorie] += total

# Résultats finaux
print("")
print("Résultats finaux")
print(f"Total positifs : {resultats['positif']}")
print(f"Total négatifs : {resultats['negatif']}")

# Graphique
categories = list(resultats.keys())
valeurs = list(resultats.values())

# Taille du graphique 
plt.figure(figsize=(10, 6))

# Diagramme en barres avec une couleur différente pour chaque catégorie
plt.bar(categories, valeurs, color=["#606F49", "#966B68"])

# Titre du graphique
plt.title("Analyse des émotions liées au travail via Giphy")

# Nom de l’axe horizontal (les catégories analysées)
plt.xlabel("Catégories")

# Nom de l’axe vertical (nombre total de GIFs récupérés)
plt.ylabel("Nombre total de GIFs")

# Permet de sauvegarder automatiquement le graphique au format image sur l’ordinateur 
plt.savefig("analyse_giphy_resultat.png")

# Permet d’afficher le graphique à l'écran
plt.show() 