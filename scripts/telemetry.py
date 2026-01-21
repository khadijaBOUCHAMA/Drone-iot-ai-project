import airsim
import time

client = airsim.MultirotorClient()
client.confirmConnection()

while True:
    # Récupérer l'état du drone
    state = client.getMultirotorState()

    # Position
    pos = state.kinematics_estimated.position
    print(f"Position: X={pos.x_val:.2f}, Y={pos.y_val:.2f}, Z={pos.z_val:.2f}")

    # Vitesse
    vel = state.kinematics_estimated.linear_velocity
    speed = (vel.x_val**2 + vel.y_val**2 + vel.z_val**2)**0.5
    print(f"Vitesse: {speed:.2f} m/s")

    # Batterie (simulée)
    print("Batterie: 85%")

    print("-" * 50)
    time.sleep(1)
