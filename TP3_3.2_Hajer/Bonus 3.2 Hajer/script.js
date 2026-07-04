// *******************************************************
// Nom ......... : script.js
// Rôle ........ : Détection de sourires en temps réel via webcam avec FastAPI, WebSocket, OpenCV et Haar Cascade
// Auteur ...... : Hajer KAOUACHE
// Version ..... : V0.1 du 19/05/2026
// Licence ..... : Réalisé dans le cadre du cours UE Outils informatiques collaboratifs (Exercice Bonus 3.2)
// Usage ....... : python -m http.server 9000
// *******************************************************

const IMAGE_INTERVAL_MS = 42;
// Pour 24 images par seconde

// Dessin des rectangles autour des sourires détectés
const drawSmileRectangles = (video, canvas, smiles) => {

  const ctx = canvas.getContext('2d');

  ctx.width = video.videoWidth;
  ctx.height = video.videoHeight;

  ctx.beginPath();

  ctx.clearRect(0, 0, ctx.width, ctx.height);

  for (const [x, y, width, height] of smiles.smiles) {

    // Couleur du rectangle
    ctx.strokeStyle = "#49fb35";

    ctx.beginPath();

    // Dessin du rectangle
    ctx.rect(x, y, width, height);

    ctx.stroke();
  }

};

// Démarrage de la détection des sourires
const startSmileDetection = (video, canvas, deviceId) => {

  // Connexion à la WebSocket FastAPI
  const socket = new WebSocket('ws://localhost:8000/smile-detection');

  let intervalId;

  // Lorsque la connexion est ouverte
  socket.addEventListener('open', function () {

    // Accès à la webcam
    navigator.mediaDevices.getUserMedia({

      audio: false,

      video: {
        deviceId,
        width: { max: 640 },
        height: { max: 480 },
      },

    }).then(function (stream) {
      video.srcObject = stream;

      video.play().then(() => {

        // Adaptation des dimensions du canvas
        canvas.width = video.videoWidth;
        canvas.height = video.videoHeight;

        // Envoi d'une image toutes les 42 ms
        intervalId = setInterval(() => {

          // Création d'un canvas temporaire
          const canvas = document.createElement('canvas');

          const ctx = canvas.getContext('2d');

          canvas.width = video.videoWidth;
          canvas.height = video.videoHeight;

          // Capture de l'image vidéo
          ctx.drawImage(video, 0, 0);

          // Conversion en JPEG puis envoi dans la WebSocket
          canvas.toBlob((blob) => socket.send(blob), 'image/jpeg');

        }, IMAGE_INTERVAL_MS);

      });

    });

  });

  // Réception du résultat envoyé par FastAPI
  socket.addEventListener('message', function (event) {

    drawSmileRectangles(
      video,
      canvas,
      JSON.parse(event.data)
    );

  });

  // Fermeture de la connexion
  socket.addEventListener('close', function () {

    window.clearInterval(intervalId);

    video.pause();

  });

  return socket;

};

// Chargement de la page HTML
window.addEventListener('DOMContentLoaded', (event) => {

  const video = document.getElementById('video');
  const canvas = document.getElementById('canvas');

  const cameraSelect = document.getElementById('camera-select');

  let socket;

  // Recherche des webcams disponibles
  navigator.mediaDevices.enumerateDevices().then((devices) => {

    for (const device of devices) {

      if (device.kind === 'videoinput' && device.deviceId) {

        const deviceOption = document.createElement('option');

        deviceOption.value = device.deviceId;

        deviceOption.innerText = device.label;

        cameraSelect.appendChild(deviceOption);
      }

    }

  });

  // Lors du clic sur le bouton "Démarrer"
  document.getElementById('form-connect').addEventListener('submit', (event) => {

    event.preventDefault();

    // Fermeture de l’ancienne WebSocket
    if (socket) {
      socket.close();
    }

    // Récupération de la caméra sélectionnée
    const deviceId = cameraSelect.value;

    // Démarrage de la détection des sourires
    socket = startSmileDetection(video, canvas, deviceId);

  });

});