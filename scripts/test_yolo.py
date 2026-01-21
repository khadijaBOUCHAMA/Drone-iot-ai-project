import airsim
import cv2
import numpy as np
from ultralytics import YOLO

# Connexion
client = airsim.MultirotorClient()
client.confirmConnection()

# Charger YOLO
print("🤖 Chargement YOLO...")
model = YOLO('yolov8n.pt')
print("✅ Modèle chargé")

print("📸 Capture et détection...")

# Capturer 5 images
for i in range(5):
    # Capturer
    responses = client.simGetImages([
        airsim.ImageRequest("0", airsim.ImageType.Scene, False, False)
    ])
    
    response = responses[0]
    img1d = np.frombuffer(response.image_data_uint8, dtype=np.uint8)
    img_rgb = img1d.reshape(response.height, response.width, 3)
    
    # Détecter
    results = model(img_rgb)
    annotated = results[0].plot()
    
    # Afficher
    cv2.imshow("YOLO Detection", annotated)
    
    # Afficher résultats
    detections = len(results[0].boxes)
    print(f"Frame {i+1} : {detections} objets détectés")
    
    for box in results[0].boxes:
        cls = int(box.cls[0])
        conf = float(box.conf[0])
        label = model.names[cls]
        if conf > 0.5:
            print(f"  - {label} ({conf:.2f})")
    
    if cv2.waitKey(1000) & 0xFF == ord('q'):
        break

cv2.destroyAllWindows()
print("✅ Test YOLO terminé")