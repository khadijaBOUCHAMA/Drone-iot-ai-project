import airsim

client = airsim.MultirotorClient()
client.confirmConnection()
client.enableApiControl(True)
client.armDisarm(True)

# Décoller
client.takeoffAsync().join()

# Aller à différents points (waypoints)
print("📍 Waypoint 1")
client.moveToPositionAsync(10, 0, -10, 5).join()

print("📍 Waypoint 2")
client.moveToPositionAsync(10, 10, -10, 5).join()

print("📍 Waypoint 3")
client.moveToPositionAsync(0, 10, -10, 5).join()

# Retour au point de départ
print("🏠 Retour à la base")
client.moveToPositionAsync(0, 0, 5, 5).join()

# Atterrir
client.landAsync().join()
client.armDisarm(False)
