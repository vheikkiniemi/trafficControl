"""Shared configuration for the S2 MQTT examples."""

import os

BROKER = os.getenv("MQTT_BROKER", "192.168.1.100")
PORT = int(os.getenv("MQTT_PORT", "1883"))
USERNAME = os.getenv("MQTT_USERNAME")
PASSWORD = os.getenv("MQTT_PASSWORD")


def configure_auth(client):
    """Add authentication only when a username has been configured."""
    if USERNAME:
        client.username_pw_set(USERNAME, PASSWORD)


def topic(path):
    """Create a topic below devices/."""
    return f"devices/{path}"
