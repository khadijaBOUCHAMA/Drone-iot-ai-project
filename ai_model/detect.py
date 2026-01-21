import airsim
import cv2
import numpy as np
from ultralytics import YOLO
import time

# ===============================
# 1. Charger le modèle YOLO
# ===============================
model = YOLO("yolov8n.pt")  # Modèle YOLOv8

# ===============================
# 2. Connexion AirSim
# ===============================
client = airsim.MultirotorClient()
client.confirmConnection()
print("✅ Connecté à AirSim")

client.enableApiControl(True)
client.armDisarm(True)

# ===============================
# 3. Décollage
# ===============================
print("🚀 Décollage...")
client.takeoffAsync().join()
client.moveToZAsync(-10, 2).join()  # Altitude -10m

# ===============================
# 4. Fonction détection obstacle
# ===============================


def obstacle_detected(results):
    for r in results:
        for box in r.boxes:
            if int(box.cls) in [0, 47, 49]:  # classes à surveiller
                return True
    return False


# ===============================
# 5. Grand tour – patrouille
# ===============================
print("🌍 Début grand tour – couverture complète")

# Grand rectangle (presque toute la map Blocks)
directions = [
    (1, 0, 0),    # avant
    (0, 1, 0),    # droite
    (-1, 0, 0),   # arrière
    (0, -1, 0)    # gauche
]

speed = 4          # m/s
segment_time = 30  # secondes par côté → très large

try:
    while True:
        for dx, dy, dz in directions:
            start_time = time.time()
            print(f"➡️ Direction : ({dx}, {dy})")

            while time.time() - start_time < segment_time:
                # Capture image
                responses = client.simGetImages([
                    airsim.ImageRequest(
                        "0", airsim.ImageType.Scene, False, False)
                ])
                response = responses[0]
                img1d = np.frombuffer(
                    response.image_data_uint8, dtype=np.uint8)
                img_rgb = img1d.reshape(response.height, response.width, 3)

                # YOLO détection
                results = model(img_rgb, verbose=False)

                # Affichage
                annotated = results[0].plot()
                cv2.imshow("Drone Vision - YOLO", annotated)

                # Vérification obstacle
                if obstacle_detected(results):
                    print("⚠️ Obstacle détecté → STOP")
                    client.moveByVelocityAsync(0, 0, 0, 1)
                    time.sleep(1)
                else:
                    client.moveByVelocityAsync(dx * speed, dy * speed, 0, 1)

                # Quitter avec 'q'
                if cv2.waitKey(1) & 0xFF == ord('q'):
                    raise KeyboardInterrupt

                time.sleep(0.05)

except KeyboardInterrupt:
    print("🛑 Fin du grand tour")

# ===============================
# 6. Atterrissage
# ===============================
finally:
    print("🛬 Atterrissage...")
    client.moveByVelocityAsync(0, 0, 0, 1)
    client.landAsync().join()
    client.armDisarm(False)
    client.enableApiControl(False)
    cv2.destroyAllWindows()
    print("✅ Mission terminée")
