"""Receive lamp commands and publish retained lamp status."""

import paho.mqtt.client as mqtt

from config import BROKER, PORT, configure_auth, topic

command_topic = topic("actuator/lamp/set")
status_topic = topic("actuator/lamp/status")
lamp_state = "OFF"


def publish_status(client):
    result = client.publish(status_topic, lamp_state, qos=1, retain=True)
    print(f"Status published: {lamp_state}")
    return result


def on_connect(client, userdata, flags, reason_code, properties):
    if reason_code == 0:
        print("Lamp connected")
        client.subscribe(command_topic, qos=1)
        print(f"Listening for commands on {command_topic}")
        publish_status(client)
    else:
        print(f"Connection failed: {reason_code}")


def on_message(client, userdata, message):
    global lamp_state

    command = message.payload.decode("utf-8", errors="replace").strip().upper()
    print(f"Lamp received command: {command}")

    if command not in {"ON", "OFF"}:
        print("Command rejected")
        return

    if command == lamp_state:
        print(f"Lamp is already {lamp_state}")
    else:
        lamp_state = command
        print(f"Lamp state changed to: {lamp_state}")

    publish_status(client)


client = mqtt.Client(
    callback_api_version=mqtt.CallbackAPIVersion.VERSION2,
    client_id=f"lamp-device",
)
client.on_connect = on_connect
client.on_message = on_message
configure_auth(client)

try:
    client.connect(BROKER, PORT, 60)
    client.loop_forever()
except KeyboardInterrupt:
    print("\nLamp device stopped")
finally:
    client.disconnect()
