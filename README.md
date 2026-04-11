# 🚀 PicoClaw Edge AI System (TinyML + Multi-Agent Architecture)

An **end-to-end Edge AI platform** that combines:

* 🧠 TinyML (TensorFlow Lite on Raspberry Pi Zero W)
* 🤖 Multi-Agent orchestration (PicoClaw)
* 📡 IoT data ingestion (ESP32 + MQTT)
* 📊 Real-time visualization (React Dashboard)
* ⚡ Distributed processing (Redis Queue)

---

# 🧠 Overview

This project implements a **real-time anomaly detection system** on edge devices with autonomous decision-making.

### 🔥 Key Idea

Instead of sending all data to the cloud:

👉 Perform **AI inference directly on the Raspberry Pi**
👉 Trigger **agent-based actions automatically**

---

# 🏗️ Architecture

```text
ESP32 → MQTT → Raspberry Pi Zero W
                      ↓
            Sliding Window ML (TinyML)
                      ↓
                 Redis Queue
                      ↓
            Decision Routing Layer
                      ↓
           Multi-Agent System (PicoClaw)
                      ↓
        Telegram Alerts + React Dashboard
```

---

# ✨ Features

## 🧠 AI / ML

* Sliding window time-series anomaly detection
* TensorFlow Lite (TinyML) inference on edge
* Auto-retraining pipeline (extensible)
* Model versioning ready

## 🤖 Agent System

* Multi-agent routing (fast / analysis / critical)
* Decision engine integration
* Autonomous heartbeat monitoring

## 📡 IoT Integration

* ESP32 sensor streaming via MQTT
* Real-time processing on Pi

## ⚡ System Design

* Redis-based distributed queue
* Event-driven architecture
* Decoupled producer-consumer pipeline

## 📊 Observability

* React dashboard (sensor + anomaly view)
* Telegram alerts
* Logging via systemd + journalctl

---

# 📁 Project Structure

```bash
edge-ai-system/
├── esp32/                 # Sensor publisher
├── pi/                    # Edge inference + routing
│   ├── mqtt_consumer.py
│   ├── sliding_window.py
│   ├── inference.py
│   ├── router.py
│   └── api_server.py
├── training/              # ML pipeline
│   ├── train_model.py
│   ├── export_tflite.py
│   └── retrain.py
├── models/                # TFLite models
├── dashboard/
├── src/
│   ├── components/
│   │   ├── SensorChart.tsx
│   │   ├── AnomalyAlert.tsx
│   ├── services/
│   │   └── api.ts
│   ├── types/
│   │   └── sensor.ts
│   ├── App.tsx
│   └── main.tsx
├── systemd/               # Production services
├── docs/                  # Setup + architecture
└── README.md
```

---

# ⚙️ Setup Guide (Quick Start)

## 1️⃣ Start MQTT

```bash
sudo apt install mosquitto
sudo systemctl start mosquitto
```

---

## 2️⃣ Run PicoClaw Gateway

```bash
./picoclaw gateway
```

---

## 3️⃣ Run Edge Inference

```bash
cd pi
python mqtt_consumer.py
```

---

## 4️⃣ (Optional) Start Dashboard

```bash
cd dashboard
npm start
```

---

# 🧠 ML Pipeline

### Training (local machine)

```bash
cd training
python train_model.py
python export_tflite.py
```

👉 This generates:

```bash
models/anomaly_model.tflite
```

---

### Inference (Pi)

* Sliding window collects last N values
* Model predicts anomaly score
* If score > threshold → trigger agent

---

# 🔄 Sliding Window Detection

Instead of single value:

```text
[1200] ❌
```

We use:

```text
[1200, 1300, 1250, 5000, 5200] ✅
```

👉 Detects patterns, not noise

---

# ⚡ Distributed Queue (Redis)

## Install

```bash
sudo apt install redis-server
```

## Flow

```text
MQTT → Redis → Agent Consumers
```

👉 Benefits:

* decoupling
* scalability
* fault tolerance

---

# 🤖 Multi-Agent Routing

| Agent    | Role             |
| -------- | ---------------- |
| main     | orchestration    |
| fast     | quick responses  |
| analysis | deeper reasoning |
| critical | urgent alerts    |

---

### Example Routing Logic

```python
if anomaly_score > 0.9:
    agent = "critical"
elif anomaly_score > 0.7:
    agent = "analysis"
else:
    agent = "fast"
```

---

# 📊 Dashboard (React)

Features:

* Real-time sensor graph
* Anomaly highlighting
* System status

Tech:

* React + Chart.js
* Flask API backend

---

# ⚙️ Production Deployment

## Enable services

```bash
sudo systemctl enable picoclaw.service
sudo systemctl enable picoclawbrowser.service
```

---

## Logs

```bash
journalctl -u picoclaw.service -f
```

---

# 🚨 Troubleshooting

## 401 Error (OpenRouter)

* Ensure model format:

```text
openrouter/openai/gpt-4o-mini
```

---

## Launcher Login Failed

* Set:

```ini
Environment=PICOCLAW_LAUNCHER_TOKEN=yourtoken
```

---

## Context / 402 Error

* Reduce tokens:

```json
"max_tokens": 2048
```

---

## systemd Crash

* Run manually first:

```bash
./picoclaw gateway
```

---

# 🔒 Security

* Restrict Telegram access
* Avoid exposing launcher publicly
* Move API keys to `.env`

---

# 🚀 Future Improvements

* Kafka instead of Redis
* WebSocket dashboard (real-time)
* Model versioning + A/B testing
* Auto-retraining triggers
* Kubernetes deployment

---

# 🧠 Interview Talking Points

> Built a distributed edge AI system using TinyML on Raspberry Pi, integrating real-time IoT data, multi-agent orchestration, and event-driven architecture with production deployment.

---

# ⭐ Why this project stands out

* Combines **AI + IoT + System Design**
* Demonstrates **edge computing + distributed systems**
* Shows **production-level thinking**

---

# 📌 Author

Built as part of senior-level preparation roadmap 🚀
