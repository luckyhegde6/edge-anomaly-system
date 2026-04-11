# 🚀 PicoClaw Edge AI System (TinyML + Multi-Agent Architecture)

An **end-to-end Edge AI platform** combining:

* 🧠 TinyML (TensorFlow Lite on Raspberry Pi Zero W)
* 🤖 Multi-Agent orchestration (PicoClaw)
* 📡 IoT ingestion (ESP32 + MQTT)
* ⚡ Distributed processing (Redis)
* 📊 Production-grade dashboard (React + Vite + Nginx)

---

# 🧠 Overview

This system performs **real-time anomaly detection on edge devices** and triggers **autonomous agent-based actions**.

### 🔥 Key Idea

Instead of sending all data to the cloud:

👉 Perform **AI inference locally on Raspberry Pi**
👉 Use **agents to make decisions in real-time**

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
     Telegram Alerts + Nginx Dashboard
```

---

# ✨ Features

## 🧠 AI / ML

* Sliding window time-series anomaly detection
* TensorFlow Lite (TinyML) inference
* Auto-retraining pipeline
* Fallback rule engine (resilience)

## 🤖 Agent System

* Multi-agent routing (fast / analysis / critical)
* Decision engine + heartbeat loop
* Autonomous alerting

## 📡 IoT Integration

* ESP32 → MQTT streaming
* Real-time ingestion on Pi

## ⚡ System Design

* Redis Pub/Sub queue
* Event-driven architecture
* Decoupled pipeline

## 📊 Observability

* React + TypeScript dashboard (Vite)
* Production build via Nginx
* Health checks + logs

---

# 📁 Project Structure

```bash
edge-ai-system/
├── esp32/                 # Sensor publisher
├── pi/                    # Backend + ML inference
│   ├── mqtt_consumer.py
│   ├── api_server.py
│   ├── router.py
│   ├── inference.py
│   └── config.py
├── dashboard/             # React (Vite + TS + Nginx)
├── training/              # ML training pipeline
├── models/                # TFLite models
├── docs/                  # Architecture + setup
├── docker-compose.yml
├── start_tmux.sh          # Dev orchestration
├── run_with_restart.sh
├── health_check.py
└── .env
```

---

# ⚙️ Quick Start

---

## 🟢 Option 1 — Dev Mode (tmux orchestration)

```bash
./start_tmux.sh
```

Starts:

* MQTT
* Redis
* API server
* Consumer
* PicoClaw
* Dashboard (Vite)

---

## 🐳 Option 2 — Production Mode (Docker)

```bash
docker-compose up --build
```

---

## 🌐 Access

* Dashboard → http://localhost:8080
* API → http://localhost:5000/data

---

# 📊 Dashboard (Production)

* Built using **React + TypeScript + Vite**
* Served via **Nginx (static build)**
* API proxied via `/api`

---

# 🧠 ML Pipeline

## Train (local machine)

```bash
cd training
python train_model.py
python export_tflite.py
```

## Deploy

```bash
models/anomaly_model.tflite → Raspberry Pi
```

---

# 🔄 Sliding Window Detection

```text
Input:
[1200, 1300, 1250, 5000, 5200]

Output:
Anomaly score → triggers agent
```

---

# ⚡ Redis Queue

```text
MQTT → Redis → Consumer → Agent
```

Benefits:

* decoupling
* scalability
* async processing

---

# 🤖 Multi-Agent Routing

| Score | Agent    |
| ----- | -------- |
| > 0.9 | critical |
| > 0.7 | analysis |
| ≤ 0.7 | fast     |

---

# 🧪 Health Check

```bash
python health_check.py
```

Checks:

* API
* Redis
* PicoClaw

---

# 🔁 Auto-Restart

```bash
bash run_with_restart.sh
```

Automatically restarts consumer on failure.

---

# ⚙️ Environment Config

## 📄 `.env`

```bash
MQTT_BROKER=localhost
REDIS_HOST=localhost
PICOCLAW_URL=http://127.0.0.1:18790
```

---

# 🐳 Docker (Production)

* Alpine-based containers
* Multi-stage build (frontend)
* Nginx static serving
* Auto-restart enabled

---

# 🚨 Troubleshooting

## 401 Error

Use:

```text
openrouter/openai/gpt-4o-mini
```

---

## Launcher Login Failed

```ini
Environment=PICOCLAW_LAUNCHER_TOKEN=yourtoken
```

---

## Context / 402 Error

```json
"max_tokens": 2048
```

---

## Dashboard not loading

* check API running
* check `/api` proxy

---

# 🔒 Security

* Restrict Telegram access
* Avoid exposing launcher publicly
* Use `.env` for secrets

---

# 🚀 Future Improvements

* WebSocket streaming (real-time UI)
* Kafka instead of Redis
* Model versioning + A/B testing
* Kubernetes deployment

---

# 🧠 Interview Talking Points

> Built a distributed edge AI system using TinyML with event-driven architecture, multi-agent routing, and production deployment using Docker and Nginx.

---

# ⭐ Why this project stands out

* Edge AI + IoT + System Design
* Real production deployment
* Multi-agent orchestration
* Distributed architecture

---

# 📌 Author

Built as part of senior-level preparation roadmap 🚀
