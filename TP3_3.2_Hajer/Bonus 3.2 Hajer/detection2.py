# *******************************************************
# Nom ......... : detection2.py
# Rôle ........ : Détection de sourires en temps réel via webcam avec FastAPI, WebSocket, OpenCV et Haar Cascade
# Auteur ...... : Hajer KAOUACHE
# Version ..... : V0.1 du 19/05/2026
# Licence ..... : Réalisé dans le cadre du cours UE Outils informatiques collaboratifs (Exercice Bonus 3.2)
# Usage ....... : uvicorn detection2:app --reload
# *******************************************************

import asyncio
from typing import List, Tuple
import cv2
import numpy as np
from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from pydantic import BaseModel

app = FastAPI()

# Chargement du classifieur Haar Cascade pour les sourires
cascade_classifier = cv2.CascadeClassifier(
    cv2.data.haarcascades + "haarcascade_smile.xml"
)

# Modèle Pydantic contenant les coordonnées des sourires détectés
class Smiles(BaseModel):
    smiles: List[Tuple[int, int, int, int]]

# Réception des images envoyées par la WebSocket
async def receive(websocket: WebSocket, queue: asyncio.Queue):
    bytes = await websocket.receive_bytes()

    try:
        queue.put_nowait(bytes)

    except asyncio.QueueFull:
        pass

# Détection des sourires sur les images reçues
async def detect(websocket: WebSocket, queue: asyncio.Queue):

    while True:

        # Récupération d'une image dans la file d'attente
        bytes = await queue.get()

        # Conversion des données reçues en image OpenCV
        data = np.frombuffer(bytes, dtype=np.uint8)
        img = cv2.imdecode(data, 1)

        # Conversion en niveaux de gris
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

        # Détection des sourires
        smiles = cascade_classifier.detectMultiScale(
            gray,
            scaleFactor=1.7,
            minNeighbors=20,
            minSize=(40, 40)
)
        
        # Création du résultat JSON
        if len(smiles) > 0:
            smiles_output = Smiles(smiles=smiles.tolist())
        else:
            smiles_output = Smiles(smiles=[])

        # Envoi du résultat au navigateur
        await websocket.send_json(smiles_output.dict())

# Point d’accès WebSocket pour la détection des sourires
@app.websocket("/smile-detection")
async def smile_detection(websocket: WebSocket):

    await websocket.accept()

    # File d’attente limitée à 10 images
    queue: asyncio.Queue = asyncio.Queue(maxsize=10)

    # Lancement de la détection en arrière-plan
    detect_task = asyncio.create_task(detect(websocket, queue))

    try:
        while True:
            await receive(websocket, queue)

    except WebSocketDisconnect:

        # Arrêt de la tâche lors de la fermeture
        detect_task.cancel()

        await websocket.close()

# Chargement du modèle au démarrage de l’application
@app.on_event("startup")
async def startup():

    cascade_classifier.load(
        cv2.data.haarcascades + "haarcascade_smile.xml"
    )
