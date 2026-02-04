import serial
import requests
import json
import time

SERIAL_PORT = "/dev/ttyUSB0"   # adjust if needed
BAUD_RATE = 115200
API_URL = "http://127.0.0.1:5000/api/event"

ser = serial.Serial(SERIAL_PORT, BAUD_RATE, timeout=1)
time.sleep(2)

print("Gateway listening for ESP32 JSON...")

while True:
    line = ser.readline().decode("utf-8", errors="ignore").strip()

    if not line:
        continue

    print("RAW:", line)

    if line.startswith("{") and line.endswith("}"):
        try:
            data = json.loads(line)

            response = requests.post(API_URL, json={
                "node_id": data["node_id"],
                "event_type": data["event_type"],
                "soil": data["soil"],
                "light": 0,
                "status": data["status"]
            }, timeout=3)

            print("→ Logged to backend:", response.status_code)

        except Exception as e:
            print("JSON ERROR:", e)

