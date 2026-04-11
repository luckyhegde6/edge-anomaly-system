# 🚀 PicoClaw Edge AI Setup Guide (End-to-End Production)

This guide covers:

* PicoClaw setup (LLM + agents)
* Raspberry Pi backend (MQTT + ML + Redis)
* ESP32 sensor integration
* React dashboard (Vite + Nginx)
* Dev orchestration (tmux)
* Production deployment (Docker)
* ML training pipeline
* Real-world troubleshooting

---

# 🧱 1. System Requirements

## Hardware

* Raspberry Pi Zero W (or higher)
* ESP32 (or ESP8266)
* Optional sensors (DHT11, MPU6050, etc.)

## Software

* Raspberry Pi OS (Lite recommended)
* Python 3.9+
* Node.js 18+
* Docker + Docker Compose (optional)

---

# 📦 2. Install Core Dependencies (Pi)

```bash
sudo apt update
sudo apt install -y \
  python3-pip \
  mosquitto \
  redis-server \
  git \
  tmux

pip install -r pi/requirements.txt
```

---

# 🔌 3. Setup PicoClaw (LLM + Agents)

## Install

```bash
cd ~
wget https://github.com/sipeed/picoclaw/releases/latest/download/picoclaw-linux-arm64
mv picoclaw-linux-arm64 picoclaw
chmod +x picoclaw
```

---

## Run (test)

```bash
./picoclaw gateway
```

---

## Configure

```bash
nano ~/.picoclaw/config.json
```

### ✅ Working Config

```json
{
  "models": {
    "primary": {
      "model": "openrouter/openai/gpt-4o-mini",
      "api_key": "sk-or-v1-xxxx",
      "api_base": "https://openrouter.ai/api/v1",
      "max_tokens": 2048
    }
  },
  "agents": {
    "main": { "model": "primary" },
    "fast": { "model": "primary" },
    "analysis": { "model": "primary" },
    "critical": { "model": "primary" }
  }
}
```

---

# ⚠️ Critical Rules

### ✅ Correct format

```
openrouter/<provider>/<model>
```

### ❌ Avoid

* `openrouter/auto`
* missing prefix
* large max_tokens (>4096)

---

# 🤖 4. Telegram Setup

1. Create bot via @BotFather
2. Add token:

```json
"channels": {
  "telegram": {
    "bot_token": "YOUR_BOT_TOKEN"
  }
}
```

---

# 🌐 5. Launcher (UI)

```bash
./picoclaw-launcher -public
```

Access:

```
http://<PI_IP>:18800/launcher-login
```

---

## 🔐 Fix Login Token

```ini
Environment=PICOCLAW_LAUNCHER_TOKEN=yourtoken
```

---

# ⚙️ 6. Backend Setup (Pi)

---

## Start Services

```bash
sudo systemctl start mosquitto
sudo systemctl start redis-server
```

---

## Run API Server

```bash
cd pi
python api_server.py
```

---

## Run Consumer (ML pipeline)

```bash
python mqtt_consumer.py
```

---

# 📡 7. ESP32 Setup

---

## Steps

1. Open `sensor_publisher.ino`
2. Update:

```cpp
const char* ssid = "YOUR_WIFI";
const char* password = "YOUR_PASS";
const char* mqtt_server = "PI_IP";
```

3. Upload using Arduino IDE

---

## Test MQTT

```bash
mosquitto_sub -t sensor/data
```

---

# 🧠 8. ML Training (Local Machine)

⚠️ Do NOT run on Pi

---

## Install

```bash
pip install -r training/requirements.txt
```

---

## Train

```bash
cd training
python train_model.py
```

---

## Convert

```bash
python export_tflite.py
```

---

## Deploy

```bash
models/anomaly_model.tflite → Raspberry Pi
```

---

# 📊 9. Dashboard Setup (Frontend)

---

## Dev Mode (Vite)

```bash
cd dashboard
npm install
npm run dev
```

---

## Production Mode (Nginx)

```bash
docker-compose up --build
```

Access:

```
http://localhost:8080
```

---

# 🧱 10. Dev Orchestration (tmux)

```bash
./start_tmux.sh
```

Starts:

* MQTT
* Redis
* API
* Consumer
* PicoClaw
* Dashboard

---

# 🐳 11. Production Deployment (Docker)

```bash
docker-compose up --build
```

Includes:

* MQTT (Mosquitto)
* Redis
* API
* Consumer
* Dashboard (Nginx)

---

# 🧪 12. Health Check

```bash
python health_check.py
```

---

# 🔁 13. Auto-Restart

```bash
bash run_with_restart.sh
```

---

# 🚨 14. Troubleshooting

---

## 401 Error

```
openrouter/openai/gpt-4o-mini
```

---

## Launcher Login Failed

```
PICOCLAW_LAUNCHER_TOKEN mismatch
```

---

## Context / 402 Error

```json
"max_tokens": 2048
```

---

## MQTT not working

* check WiFi
* verify topic

---

## Dashboard empty

* API not running
* wrong baseURL

---

## Docker issues

* rebuild images:

```bash
docker-compose up --build
```

---

# 🔒 15. Security Best Practices

* Use `.env` for secrets
* Restrict Telegram users
* Avoid public exposure of launcher
* Use firewall on Pi

---

# 🚀 16. Production Checklist

* [ ] MQTT running
* [ ] Redis running
* [ ] PicoClaw working
* [ ] API reachable
* [ ] Dashboard loading
* [ ] ML model loaded
* [ ] Alerts working

---

# 🧠 Architecture Summary

```
ESP → MQTT → Pi → ML → Redis → Agent → Dashboard
```

---

# 🎯 Final Outcome

You now have:

* Real-time IoT pipeline
* Edge AI inference
* Multi-agent decision system
* Production-ready deployment

---
