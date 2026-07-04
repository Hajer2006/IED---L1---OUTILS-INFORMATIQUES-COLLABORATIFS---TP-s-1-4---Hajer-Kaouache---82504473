# *******************************************************
# Nom ......... : detection.py
# Rôle ........ : Détection de sourires sur des images locales avec FastAPI, OpenCV et Haar Cascade
# Auteur ...... : Hajer KAOUACHE
# Version ..... : V0.1 du 19/05/2026
# Licence ..... : Réalisé dans le cadre du cours UE Outils informatiques collaboratifs (Exercice Bonus 3.2)
# Usage ....... : uvicorn detection:app --reload
# *******************************************************

from typing import List, Tuple

import cv2
import numpy as np
from fastapi import FastAPI, File, UploadFile
from pydantic import BaseModel

app = FastAPI()

# Chargement du classifieur Haar Cascade pour les sourires
cascade_classifier = cv2.CascadeClassifier()

# Modèle Pydantic contenant les coordonnées des sourires détectés
class Smiles(BaseModel):
    smiles: List[Tuple[int, int, int, int]]

# Point d’accès POST pour envoyer une image
@app.post("/smile-detection", response_model=Smiles)

async def smile_detection(image: UploadFile = File(...)) -> Smiles:

    # Conversion du fichier image en tableau NumPy
    data = np.fromfile(image.file, dtype=np.uint8)

    # Décodage de l’image avec OpenCV
    image = cv2.imdecode(data, cv2.IMREAD_UNCHANGED)

    # Conversion en niveaux de gris
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    # Détection des sourires
    smiles = cascade_classifier.detectMultiScale(gray)

    # Création du résultat JSON
    if len(smiles) > 0:
        smiles_output = Smiles(smiles=smiles.tolist())

    else:
        smiles_output = Smiles(smiles=[])

    return smiles_output

# Chargement du modèle Haar Cascade au démarrage
@app.on_event("startup")

async def startup():

    cascade_classifier.load(
        cv2.data.haarcascades + "haarcascade_smile.xml"
    ) 