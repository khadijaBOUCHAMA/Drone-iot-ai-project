import airsim
import cv2
import numpy as np
from ultralytics import YOLO
import time

# Connexion AirSim
client = airsim.MultirotorClient()
client.confirmConnection()
client.enableApiControl(True)
client.armDisarm(True)

# Décollage
client.takeoffAsync().join()
time.sleep(1)
print("🚁 Drone en vol")

# Charger YOLO
model = YOLO("yolov8n.pt")
print("🤖 YOLO chargé")

# Paramètres
yaw_rate = 20       # degrés / seconde
duration = 1        # secondes par rotation partielle
steps = int(360 / yaw_rate)

scale = 1.8         # 🔍 facteur d'agrandissement image

print("🔄 Rotation + détection en cours...")

for i in range(steps):
    # Rotation du drone
    client.rotateByYawRateAsync(yaw_rate, duration)

    # Capture image
    responses = client.simGetImages([
        airsim.ImageRequest(0, airsim.ImageType.Scene, False, False)
    ])

    response = responses[0]
    img1d = np.frombuffer(response.image_data_uint8, dtype=np.uint8)
    img_rgb = img1d.reshape(response.height, response.width, 3)

    # YOLO
    results = model(img_rgb)
    annotated = results[0].plot()

    # 🔍 Agrandir l'image
    h, w, _ = annotated.shape
    enlarged = cv2.resize(
        annotated,
        (int(w * scale), int(h * scale)),
        interpolation=cv2.INTER_LINEAR
    )

    # Affichage
    cv2.imshow("Drone Rotation + YOLO", enlarged)

    # Log détections
    print(f"Étape {i+1}/{steps} → {len(results[0].boxes)} objets")

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

    time.sleep(0.1)

# Atterrissage
client.landAsync().join()
client.armDisarm(False)
client.enableApiControl(False)

cv2.destroyAllWindows()
print("✅ Mission terminée")
