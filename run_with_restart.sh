#!/bin/bash

echo "🔁 Starting MQTT consumer with auto-restart..."

while true; do
  python3 mqtt_consumer.py
  echo "❌ Crashed. Restarting in 3 seconds..."
  sleep 3
done