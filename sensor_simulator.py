
import os
import json
import random
import time
from datetime import datetime, timezone
from dotenv import load_dotenv
from azure.iot.device import IoTHubDeviceClient, Message

load_dotenv()

# Sensor locations and connection strings
sensors = [
    {
        "deviceId": "dows-lake",
        "location": "Dow's Lake",
        "connection_string": os.getenv("DOWS_LAKE_CONNECTION_STRING"),
        "ice_range": (30, 38),
        "temperature_range": (-8, -3)
    },
    {
        "deviceId": "fifth-avenue",
        "location": "Fifth Avenue",
        "connection_string": os.getenv("FIFTH_AVENUE_CONNECTION_STRING"),
        "ice_range": (25, 29),
        "temperature_range": (-1.8, 0)
    },
    {
        "deviceId": "nac",
        "location": "NAC",
        "connection_string": os.getenv("NAC_CONNECTION_STRING"),
        "ice_range": (18, 24),
        "temperature_range": (-1, 2)
    }
]


# Generate simulated sensor readings
def generate_data(sensor):
    return {
        "deviceId": sensor["deviceId"],
        "location": sensor["location"],
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "iceThickness": round(random.uniform(*sensor["ice_range"]), 2),
        "surfaceTemperature": round(
            random.uniform(*sensor["temperature_range"]), 2
        ),
        "snowAccumulation": round(random.uniform(0, 8), 2),
        "externalTemperature": round(random.uniform(-15, 2), 2)
    }


def main():
    clients = []

    try:
        # Connect all three sensors
        for sensor in sensors:
            if not sensor["connection_string"]:
                raise ValueError(
                    f"Missing connection string for {sensor['location']}"
                )

            client = IoTHubDeviceClient.create_from_connection_string(
                sensor["connection_string"]
            )

            clients.append((sensor, client))
            client.connect()

            print(f"Connected: {sensor['location']}")

        print("\nStarting Rideau Canal sensor simulation...\n")

        # Send readings every 10 seconds
        while True:
            for sensor, client in clients:
                data = generate_data(sensor)

                message = Message(json.dumps(data))
                message.content_type = "application/json"
                message.content_encoding = "utf-8"

                client.send_message(message)

                print(f"Sent: {json.dumps(data)}")

            time.sleep(10)

    except KeyboardInterrupt:
        print("\nStopping sensor simulation...")

    finally:
        for sensor, client in clients:
            client.shutdown()
            print(f"Disconnected: {sensor['location']}")


if __name__ == "__main__":
    main()

