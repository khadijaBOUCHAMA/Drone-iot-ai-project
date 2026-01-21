import airsim

client = airsim.MultirotorClient()
client.confirmConnection()
print("✅ Connexion AirSim OK")

state = client.getMultirotorState()
pos = state.kinematics_estimated.position
print(f"Position : X={pos.x_val:.2f}, Y={pos.y_val:.2f}, Z={pos.z_val:.2f}")