# 🏗️ architecture.md

# Edge AI Anomaly Detection System — Architecture

## 🧠 Overview

This system is an **edge-first, event-driven AI platform** that performs real-time anomaly detection on IoT data using TinyML and routes decisions through a multi-agent system.

---

## 🎯 Design Goals

* Low-latency inference (edge processing)
* Reduced cloud dependency
* Modular and scalable architecture
* Fault-tolerant data pipeline
* Autonomous decision-making

---

## 🏗️ High-Level Architecture

```
ESP32 → MQTT → Raspberry Pi Zero W
                      ↓
              Sliding Window Buffer
                      ↓
            TinyML Inference (TFLite)
                      ↓
               Redis Queue (Pub/Sub)
                      ↓
              Decision Router Layer
                      ↓
         Multi-Agent System (PicoClaw)
                      ↓
     Telegram Alerts + React Dashboard
```

---

## 🔩 Components Breakdown

---

### 📡 1. Data Source (ESP32)

* Reads sensor values (analog/digital)
* Publishes JSON payload to MQTT topic

Example:

```json
{
  "value": 1234.5,
  "ts": 1710000000
}
```

---

### 📬 2. MQTT Broker

* Lightweight messaging layer (Mosquitto)
* Enables decoupling between devices and processing

---

### 🧠 3. Edge Processing (Raspberry Pi)

#### a. Sliding Window Buffer

* Maintains last N values
* Converts raw stream → time-series context

```
[1200, 1300, 1250, 5000, 5200]
```

---

#### b. TinyML Inference (TFLite)

* Runs optimized model locally
* Outputs anomaly score (0–1)

---

#### c. Fallback Rule Engine

* Used if ML fails
* Ensures system resilience

---

### ⚡ 4. Redis Queue

* Pub/Sub model
* Decouples inference from decision layer

Benefits:

* scalability
* async processing
* fault isolation

---

### 🤖 5. Decision Router

Routes events based on severity:

| Score | Agent    |
| ----- | -------- |
| > 0.9 | critical |
| > 0.7 | analysis |
| ≤ 0.7 | fast     |

---

### 🧠 6. Multi-Agent System (PicoClaw)

* Handles reasoning and actions
* Executes:

  * alerts
  * recommendations
  * automation

---

### 📊 7. Dashboard (React + Vite)

* Displays:

  * sensor data
  * anomaly events
* Polls Flask API (or WebSocket in future)

---

### 🔌 8. API Layer (Flask)

* Serves latest processed data
* Acts as bridge between Pi and UI

---

## 🔁 Data Flow

```
1. ESP → MQTT publish
2. Pi → consumes message
3. Sliding window update
4. ML inference
5. Redis publish
6. Router decides agent
7. Agent triggers alert
8. API stores data
9. React dashboard fetches data
```

---

## 🧠 Key Design Decisions

### Edge Inference

* reduces latency
* works offline

### Sliding Window

* captures temporal patterns
* improves anomaly accuracy

### Redis Queue

* enables scaling
* avoids tight coupling

### Multi-Agent Routing

* separates concerns
* optimizes cost/performance

---

## ⚖️ Trade-offs

| Decision          | Trade-off              |
| ----------------- | ---------------------- |
| Edge ML           | limited model size     |
| Redis             | added infra complexity |
| Polling dashboard | not real-time          |

---

## 🚀 Future Improvements

* WebSocket streaming (real-time UI)
* Kafka instead of Redis
* Model versioning + A/B testing
* Kubernetes deployment
* Online learning

---

## 🧠 Interview Talking Points

* Event-driven architecture
* Edge AI vs cloud trade-offs
* Distributed system design
* Multi-agent orchestration
* Fault tolerance strategies
