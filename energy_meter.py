"""
Energy meter simulator for ThingsBoard Cloud.
Sends telemetry (voltage, current, power, energy_kwh)
and handles RPC commands such as resetEnergy.
"""

import json
import random
import time
import paho.mqtt.client as mqtt

THINGSBOARD_HOST = "thingsboard.cloud"
ACCESS_TOKEN = "z3ec4x6dey6t6frez9iz"
PORT = 1883


class EnergyMeter:
    """Energy meter with telemetry + RPC reset."""

    def __init__(self):
        self.energy_kwh = 0.0

    def generate_telemetry(self):
        """Generate random realistic electric measurements."""
        voltage = round(220 + random.random() * 10, 2)
        current = round(2 + random.random(), 2)
        power = round(voltage * current, 2)

        # accumulate energy
        self.energy_kwh += power * (5 / 3600)

        return {
            "voltage": voltage,
            "current": current,
            "power": power,
            "energy_kwh": round(self.energy_kwh, 4),
        }

    def reset_energy(self):
        """Reset the energy counter."""
        self.energy_kwh = 0


meter = EnergyMeter()

client = mqtt.Client()
client.username_pw_set(ACCESS_TOKEN)


def on_rpc_request(mqtt_client, _userdata, msg):
    """
    Handles ThingsBoard RPC requests.

    Example:
    {"method": "resetEnergy", "params": true}
    """
    payload = json.loads(msg.payload.decode())
    request_id = msg.topic.split("/")[-1]

    print("RPC received:", payload)

    if payload.get("method") == "resetEnergy":
        meter.reset_energy()
        print("Energy RESET.")

        response_topic = f"v1/devices/me/rpc/response/{request_id}"
        mqtt_client.publish(response_topic, json.dumps({"result": "OK"}))

        print("RPC response sent.")


client.on_message = on_rpc_request
client.connect(THINGSBOARD_HOST, PORT, 60)
client.subscribe("v1/devices/me/rpc/request/+")
client.loop_start()

print("Energy Meter Simulator Started.")

while True:
    telemetry = meter.generate_telemetry()
    client.publish("v1/devices/me/telemetry", json.dumps(telemetry))
    print("Published:", telemetry)

    time.sleep(5)
