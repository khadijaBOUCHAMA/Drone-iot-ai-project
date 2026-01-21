import paho.mqtt.client as mqtt
import json
import time

# Token ThingsBoard
ACCESS_TOKEN = "Ln53JYGQKB06eXXji5Fe"

mqtt_client = mqtt.Client()
mqtt_client.username_pw_set(ACCESS_TOKEN)
mqtt_client.connect("localhost", 1883, 60)

while True:
    telemetry = {
        "altitude": 15.5,
        "speed": 3.2,
        "battery": 85,
        "latitude": 33.5731,
        "longitude": -7.5898
    }

    mqtt_client.publish("v1/devices/me/telemetry", json.dumps(telemetry))
    time.sleep(1)
