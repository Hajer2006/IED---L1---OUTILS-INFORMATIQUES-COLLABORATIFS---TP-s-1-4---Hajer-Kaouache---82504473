# *******************************************************
# Nom ......... : app.py
# Rôle ........ : Application Streamlit pour affichage d'images (TP4)
# Auteur ...... : Hajer KAOUACHE
# Version ..... : V0.1 du 02/06/2026
# Licence ..... : Réalisé dans le cadre du cours UE Outils informatiques collaboratifs (Exercice 4.2)
# Usage ....... : streamlit run app.py
# *******************************************************

# Import des bibliothèques
import streamlit as st
import folium
from streamlit.components.v1 import html
from PIL import Image
import piexif
import piexif.helper

# Titre de l'application Streamlit
st.title("Projet Streamlit")
st.write("métadonnées EXIF")

# Chargement et affichage de l’image
img = Image.open("emma_watson.jpg")
st.image(img, caption="Emma Watson")

# Conversion degré (format EXIF (degrés, minutes, secondes)
def to_deg(value):
    d = int(value)
    m = int((value - d) * 60)
    s = int(((value - d) * 60 - m) * 60 * 100)
    return (d, 1), (m, 1), (s, 100)

# Récupération des EXIF existants de l’image
exif_bytes = img.info.get("exif")

# Si EXIF existe on le charge sinon on crée une structure vide
if exif_bytes:
    exif_dict = piexif.load(exif_bytes)
else:
    exif_dict = {"0th": {}, "Exif": {}, "GPS": {}, "1st": {}, "thumbnail": None}

# Interface utilisateur pour entrer latitude et longitude
lat = st.number_input("Latitude", value=48.8566)
lon = st.number_input("Longitude", value=2.3522)

# Conversion des coordonnées en format EXIF
lat_deg = to_deg(abs(lat))
lon_deg = to_deg(abs(lon))

# Injection des coordonnées GPS dans les EXIF
exif_dict["GPS"] = {
    piexif.GPSIFD.GPSLatitude: lat_deg,
    piexif.GPSIFD.GPSLatitudeRef: b"N" if lat >= 0 else b"S",
    piexif.GPSIFD.GPSLongitude: lon_deg,
    piexif.GPSIFD.GPSLongitudeRef: b"E" if lon >= 0 else b"W",
}

# Sauvegarde de l’image avec les nouveaux EXIF GPS
img.save("emma_gps.jpg", exif=piexif.dump(exif_dict))
st.success("GPS EXIF modifié avec succès")

# FORMULAIRE EXIF
st.header("Modification des métadonnées EXIF")

# Champs du formulaire
auteur = st.text_input("Auteur")
titre = st.text_input("Titre")
description = st.text_area("Description")
appareil = st.text_input("Appareil")
date_photo = st.date_input("Date")
ville = st.text_input("Ville")
pays = st.text_input("Pays")
copyright_txt = st.text_input("Copyright")
commentaire = st.text_area("Commentaire")

# Si bouton cliqué = mise à jour EXIF
if st.button("Valider métadonnées"):

    exif_dict["0th"][piexif.ImageIFD.Artist] = auteur.encode()
    exif_dict["0th"][piexif.ImageIFD.ImageDescription] = description.encode()
    exif_dict["0th"][piexif.ImageIFD.Copyright] = copyright_txt.encode()
    exif_dict["0th"][piexif.ImageIFD.Model] = appareil.encode()
    exif_dict["0th"][piexif.ImageIFD.Software] = titre.encode()
    exif_dict["0th"][piexif.ImageIFD.DateTime] = date_photo.strftime("%Y:%m:%d %H:%M:%S").encode()

    exif_dict["0th"][piexif.ImageIFD.HostComputer] = ville.encode()
    exif_dict["0th"][piexif.ImageIFD.Make] = pays.encode()

    exif_dict["Exif"][piexif.ExifIFD.UserComment] = piexif.helper.UserComment.dump(commentaire)

    img.save("emma_gps.jpg", exif=piexif.dump(exif_dict))
    st.success("Métadonnées EXIF enregistrées")

# LECTURE GPS
img_gps = Image.open("emma_gps.jpg")
exif_data = img_gps.getexif()

gps_info = exif_data.get_ifd(0x8825)

# Conversion EXIF
def convert(value):
    d = value[0][0] / value[0][1]
    m = value[1][0] / value[1][1]
    s = value[2][0] / value[2][1]
    return d + m/60 + s/3600

lat_carte = lat
lon_carte = lon

# Si GPS présent = extraction
if gps_info:
    try:
        lat_carte = convert(gps_info[2])
        lon_carte = convert(gps_info[4])

        if gps_info.get(1) in [b"S", "S"]:
            lat_carte = -lat_carte
        if gps_info.get(3) in [b"W", "W"]:
            lon_carte = -lon_carte
    except:
        pass

# Affichage coordonnées
st.write("GPS :", lat_carte, lon_carte)

# Carte 1 : position de la photo
m = folium.Map(location=[lat_carte, lon_carte], zoom_start=10)
folium.Marker([lat_carte, lon_carte]).add_to(m)
html(m._repr_html_(), height=400)

# Titre carte des lieux 
st.header("Carte des lieux")

# Liste des POI
lieux = {
    "Paris": [48.8566, 2.3522],
    "Londres": [51.5074, -0.1278],
    "Istanbul": [41.0082, 28.9784],
    "Séoul": [37.5665, 126.9780],
    "Kuala Lumpur": [3.1390, 101.6869],
    "Mascate": [23.5880, 58.3829],
    "Helsinki": [60.1699, 24.9384]
}

# Carte monde
map2 = folium.Map(location=[48.8566, 2.3522], zoom_start=2)

coords = []
for nom, coord in lieux.items():
    folium.Marker(coord, tooltip=nom).add_to(map2)
    coords.append(coord)

# Lien entre les points (trajets)
folium.PolyLine(coords, color="blue").add_to(map2)

html(map2._repr_html_(), height=500)