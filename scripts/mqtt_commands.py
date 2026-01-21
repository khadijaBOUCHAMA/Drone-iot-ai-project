import airsim
import paho.mqtt.client as mqtt
import json

airsim_client = airsim.MultirotorClient()
airsim_client.confirmConnection()
airsim_client.enableApiControl(True)
airsim_client.armDisarm(True)

def on_message(client, userdata, msg):
    command = json.loads(msg.payload)
    print(f"📥 Commande reçue: {command}")
    
    if command["action"] == "takeoff":
        airsim_client.takeoffAsync()
    
    elif command["action"] == "land":
        airsim_client.landAsync()
    
    elif command["action"] == "goto":
        x, y, z = command["x"], command["y"], command["z"]
        airsim_client.moveToPositionAsync(x, y, z, 5)
    
    elif command["action"] == "return_home":
        airsim_client.goHomeAsync()

mqtt_client = mqtt.Client()
mqtt_client.on_message = on_message
mqtt_client.connect("localhost", 1883, 60)
mqtt_client.subscribe("drone/commands")

print("🎮 En attente de commandes...")
mqtt_client.loop_forever()