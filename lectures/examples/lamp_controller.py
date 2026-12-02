"""Interactively publish ON and OFF lamp commands."""

import paho.mqtt.client as mqtt

from config import BROKER, PORT, configure_auth, topic

command_topic = topic("actuator/lamp/set")
client = mqtt.Client(
    callback_api_version=mqtt.CallbackAPIVersion.VERSION2,
    client_id=f"lamp-controller",
)
configure_auth(client)

try:
    client.connect(BROKER, PORT, 60)
    client.loop_start()
    print("Enter ON, OFF, or EXIT")

    while True:
        command = input("Controller command: ").strip().upper()
        if command == "EXIT":
            break
        if command not in {"ON", "OFF"}:
            print("Invalid command. Use ON, OFF, or EXIT.")
            continue

        result = client.publish(command_topic, command, qos=1, retain=False)
        result.wait_for_publish()
        print(f"Command published: {command}")
finally:
    client.disconnect()
    client.loop_stop()
