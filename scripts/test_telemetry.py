import airsim
import paho.mqtt.client as mqtt
import json
import time

# Connexion AirSim
airsim_client = airsim.MultirotorClient()
airsim_client.confirmConnection()

# Connexion MQTT
mqtt_client = mqtt.Client()
mqtt_client.connect("localhost", 1883, 60)

print("📡 Envoi télémétrie...")

for i in range(10):
    # Lire données
    state = airsim_client.getMultirotorState()
    pos = state.kinematics_estimated.position

    # Créer message
    telemetry = {
        "altitude": round(-pos.z_val, 2),
        "x": round(pos.x_val, 2),
        "y": round(pos.y_val, 2),
        "timestamp": time.time()
    }

    # Publier
    mqtt_client.publish("drone/telemetry", json.dumps(telemetry))
    print(f"✅ Envoyé : {telemetry}")

    time.sleep(1)

print("🎉 Test terminé")
