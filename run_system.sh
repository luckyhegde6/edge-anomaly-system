#!/bin/bash

echo "🚀 Starting Edge AI System..."

# ==============================
# 1. Start System Services
# ==============================

echo "🔧 Starting Mosquitto (MQTT)..."
sudo systemctl start mosquitto

echo "🔧 Starting Redis..."
sudo systemctl start redis-server

sleep 2

# ==============================
# 2. Start PicoClaw Gateway
# ==============================

echo "🤖 Starting PicoClaw Gateway..."
cd ~
./picoclaw gateway > logs_picoclaw.txt 2>&1 &

sleep 3

# ==============================
# 3. Start API Server
# ==============================

echo "🌐 Starting Flask API..."
cd ~/edge-ai-system/pi
python3 api_server.py > logs_api.txt 2>&1 &

sleep 2

# ==============================
# 4. Start MQTT Consumer
# ==============================

echo "📡 Starting MQTT Consumer..."
python3 mqtt_consumer.py > logs_consumer.txt 2>&1 &

sleep 2

# ==============================
# 5. Start React Dashboard
# ==============================

echo "📊 Starting React Dashboard..."
cd ~/edge-ai-system/dashboard
npm run dev > logs_dashboard.txt 2>&1 &

sleep 2

# ==============================
# 6. Final Output
# ==============================

echo ""
echo "✅ System Started Successfully!"
echo ""
echo "📡 MQTT running"
echo "🤖 PicoClaw running"
echo "🌐 API: http://localhost:5000"
echo "📊 Dashboard: http://localhost:5173"
echo ""
echo "📜 Logs:"
echo " - logs_picoclaw.txt"
echo " - logs_api.txt"
echo " - logs_consumer.txt"
echo " - logs_dashboard.txt"