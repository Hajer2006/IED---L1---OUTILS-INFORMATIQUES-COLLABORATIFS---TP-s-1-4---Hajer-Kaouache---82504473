# *******************************************************
# Nom ......... : test_opencv.py
# Rôle ........ : Détection de sourires via webcam avec OpenCV et Haar Cascade
# Auteur ...... : Hajer KAOUACHE
# Version ..... : V0.1 du 18/05/2026
# Licence ..... : Réalisé dans le cadre du cours UE Outils informatiques collaboratifs (Exercice Bonus 3.2)
# Usage ....... : python test_opencv.py
# *******************************************************

import cv2

# Chargement du modèle Haar Cascade pour la détection des sourires
smile_cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades + "haarcascade_smile.xml"
)

# Ouverture de la webcam 
video_capture = cv2.VideoCapture(0)

while True:

    # récupération du flux d'images
    ret, frame = video_capture.read()

    # conversion en niveaux de gris et détection
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    
    # Détection des sourires de l’image
    smiles = smile_cascade.detectMultiScale(
        gray,
        scaleFactor=1.7,
        minNeighbors=20,
        minSize=(25, 25)
    )

    # dessin d'un rectange autour du ou des sourires reconnus
    for (x, y, w, h) in smiles:
        cv2.rectangle(
            img=frame,
            pt1=(x, y),
            pt2=(x + w, y + h),
            color=(0, 255, 0),
            thickness=2,
        )

    # Affichage du résultat de la détection
    cv2.imshow("Detection des sourires", frame)

    # si la touche "q" est pressée, arrêt du programme 
    if cv2.waitKey(1) == ord("q"):
        break


# Fermeture de la webcam
video_capture.release()

# Fermeture des fenêtres OpenCV
cv2.destroyAllWindows() 