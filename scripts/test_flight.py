import airsim
import time

client = airsim.MultirotorClient()
client.confirmConnection()

print("🔧 Préparation du drone...")
client.enableApiControl(True)
client.armDisarm(True)

print("🚁 Décollage...")
client.takeoffAsync().join()
time.sleep(2)

print("⬆️  Montée à 10m...")
client.moveToZAsync(-10, 5).join()
time.sleep(2)

print("📍 Déplacement vers (10, 0, -10)...")
client.moveToPositionAsync(10, 0, -10, 5).join()
time.sleep(2)

print("📍 Déplacement vers (10, 10, -10)...")
client.moveToPositionAsync(10, 10, -10, 5).join()
time.sleep(2)

print("🏠 Retour à la base...")
client.moveToPositionAsync(0, 0, -10, 5).join()
time.sleep(2)

print("🛬 Atterrissage...")
client.landAsync().join()

client.armDisarm(False)
client.enableApiControl(False)

print("✅ Mission terminée !")
