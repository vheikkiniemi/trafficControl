"""Monitor live and retained lamp status messages."""

import paho.mqtt.client as mqtt

from config import BROKER, PORT, configure_auth, topic

status_topic = topic("actuator/lamp/status")


def on_connect(client, userdata, flags, reason_code, properties):
    if reason_code == 0:
        client.subscribe(status_topic, qos=1)
        print(f"Monitoring {status_topic}")
    else:
        print(f"Connection failed: {reason_code}")


def on_message(client, userdata, message):
    status = message.payload.decode("utf-8", errors="replace")
    print(f"Lamp status: {status}")
    print(f"Retained delivery: {message.retain}")
    print("-" * 30)


client = mqtt.Client(
    callback_api_version=mqtt.CallbackAPIVersion.VERSION2,
    client_id=f"lamp-monitor",
)
client.on_connect = on_connect
client.on_message = on_message
configure_auth(client)

try:
    client.connect(BROKER, PORT, 60)
    client.loop_forever()
except KeyboardInterrupt:
    print("\nMonitor stopped")
finally:
    client.disconnect()
