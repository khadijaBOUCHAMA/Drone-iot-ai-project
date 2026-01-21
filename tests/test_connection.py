import airsim
import time

# Se connecter au simulateur
client = airsim.MultirotorClient()
client.confirmConnection()
print("✅ Connexion établie avec AirSim")

# Activer le contrôle par API
client.enableApiControl(True)
client.armDisarm(True)

# Décoller
print("🚁 Décollage...")
client.takeoffAsync().join()
print("✅ Décollage réussi")

# Rester en l'air 3 secondes
time.sleep(3)

# Atterrir
print("🛬 Atterrissage...")
client.landAsync().join()
print("✅ Atterrissage réussi")

# Désactiver
client.armDisarm(False)
client.enableApiControl(False)
