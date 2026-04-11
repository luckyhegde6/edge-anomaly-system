
# Troubleshooting

## 401 Errors
Fix model prefix + API key

## Context Exceeded
Reduce memory + max_tokens

## Launcher Login
Use PICOCLAW_LAUNCHER_TOKEN

## systemd Crash
Check:
journalctl -u picoclaw.service -f


# 🚨 MQTT Troubleshooting Guide

## ❌ Error: `mosquitto_sub: command not found`

### ✅ Cause

MQTT client tools are not installed on the system.

---

## 🛠️ Fix: Install Mosquitto Clients

```bash
sudo apt update
sudo apt install mosquitto mosquitto-clients
```

---

## 🔍 Verify Installation

```bash
mosquitto_sub --help
```

If help output appears → ✅ Installed correctly

---

# 🚀 Test MQTT Setup

---

## 1️⃣ Start MQTT Broker

```bash
sudo systemctl start mosquitto
```

---

## 2️⃣ Subscribe to Topic (Terminal 1)

```bash
mosquitto_sub -t sensor/data -v
```

---

## 3️⃣ Publish Test Message (Terminal 2)

```bash
mosquitto_pub -t sensor/data -m '{"value": 1234}'
```

---

## ✅ Expected Output

```json
sensor/data {"value": 1234}
```

---

# ⚠️ Common Mistake: Wrong Topic

❌ Incorrect:

```bash
mosquitto_sub -t sensors/#
```

✅ Correct:

```bash
mosquitto_sub -t sensor/# -v
```

👉 Your ESP32 publishes to:

```
sensor/data
```

---

# 🧠 Debug Checklist

---

## 🔹 1. Check MQTT Service Status

```bash
sudo systemctl status mosquitto
```

---

## 🔹 2. Check Port (1883)

```bash
netstat -tlnp | grep 1883
```

---

## 🔹 3. Verify ESP32 Configuration

```cpp
const char* mqtt_server = "192.168.0.9";  // Raspberry Pi IP
```

---

## 🔹 4. Network Check

* ESP32 and Pi must be on same WiFi
* Ensure port `1883` is not blocked

---

# 🔥 Pro Tip: Debug All Topics

```bash
mosquitto_sub -t "#" -v
```

👉 Shows all MQTT messages — very useful for debugging

---

# 🎯 Next Step

Once MQTT is working:

```bash
python mqtt_consumer.py
```

You should see:

* Incoming sensor values
* Anomaly detection logs
* Redis events
* Agent triggers

---

# 🧠 Summary

| Issue                     | Fix                       |
| ------------------------- | ------------------------- |
| `mosquitto_sub not found` | Install mosquitto-clients |
| No messages               | Check topic name          |
| No connection             | Check broker + network    |
| ESP not sending           | Verify IP + WiFi          |

---
