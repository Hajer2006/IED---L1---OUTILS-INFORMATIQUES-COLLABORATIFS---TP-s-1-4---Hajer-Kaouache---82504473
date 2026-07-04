# *******************************************************
# Nom ......... : app.py
# Rôle ........ : Application Streamlit autour du nombre PI
# Auteur ...... : Hajer KAOUACHE
# Version ..... : V0.1 du 08/06/2026
# Licence ..... : Réalisé dans le cadre du cours UE Outils informatiques collaboratifs (Exercice 4.3 Bonus)
# Usage ....... : streamlit run app.py
# *******************************************************

# Import de la bibliothèque Streamlit pour créer l'application 
import streamlit as st

# Titre de l’application 
st.title("Bonus 4.3")

# Sous-titre consigne 1
st.header("Recherche d'une date de naissance dans PI")

# L'utilisateur saisit sa date de naissance via un calendrier
date = st.date_input("Choisis ta date de naissance")

# Sous-titre consigne 2
st.header("Recherche jour de naissance")

# Consigne 2 : jour de naissance
jour = date.strftime("%A")
st.text_input("Jour de naissance :", value=jour, disabled=True)

# Conversion de la date en format JJMMYYYY pour la recherche dans PI
date_pi = date.strftime("%d%m%Y")

# Ouverture du fichier qui contient les 1 million de décimales de PI
with open("pi.txt", "r") as f:
    pi = f.read()

# Sous-titre consigne 3
st.header("Somme des décimales de PI")

# Nettoyage du contenu du fichier
pi_nettoye = ""

for caractere in pi:
    if caractere.isdigit():
        pi_nettoye += caractere

# Somme des 20 premières décimales
somme20 = sum(int(chiffre) for chiffre in pi_nettoye[:20])

# Somme des 12² = 144 premières décimales
somme144 = sum(int(chiffre) for chiffre in pi_nettoye[:144])

st.text_input("Somme des 20 premières décimales :", value=str(somme20), disabled=True)

st.text_input("Somme des 144 premières décimales :", value=str(somme144), disabled=True)

st.info("Remarque : les deux sommes sont différentes. La somme des 144 premières décimales est plus grande car elle contient plus de chiffres que celle des 20 premières.")

# Bouton pour déclencher la recherche
if st.button("Rechercher dans PI"):

    # Vérifie si la date est présente dans PI
    if date_pi in pi:
        st.success("Date trouvée dans PI !")
    else:
        st.error("Date NON trouvée dans les 1 million de décimales") 

# Consigne 4 : vidéo
st.header("Vidéo YouTube de la somme de tous les nombres entiers naturels est égal à -1/12")

st.video("https://www.youtube.com/watch?v=w-I6XTVZXww")