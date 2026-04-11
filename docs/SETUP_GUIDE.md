# 🚀 PicoClaw Setup Guide (Raspberry Pi Zero W)

This guide covers:

* Fresh installation
* OpenRouter configuration
* Telegram integration
* Launcher setup
* Production deployment (systemd)
* Troubleshooting (real-world issues)

---

# 🧱 1. System Requirements

* Raspberry Pi Zero W (or higher)
* Raspberry Pi OS (Lite recommended)
* Python 3.9+
* Internet connection

---

# 📦 2. Install PicoClaw

```bash
cd ~
wget https://github.com/sipeed/picoclaw/releases/latest/download/picoclaw-linux-arm64
mv picoclaw-linux-arm64 picoclaw
chmod +x picoclaw
```

---

# ▶️ 3. Run PicoClaw (First Test)

```bash
./picoclaw gateway
```

Expected:

* Gateway starts
* Telegram connects (if configured)
* No crashes

---

# 🧠 4. Configuration (CRITICAL)

Create config:

```bash
nano ~/.picoclaw/config.json
```

---

## ✅ Minimal Working Config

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
    "main": {
      "model": "primary"
    },
    "sub": {
      "model": "primary"
    },
    "backup": {
      "model": "primary"
    }
  }
}
```

---

## ⚠️ IMPORTANT RULES

### ✅ Correct model format

```
openrouter/<provider>/<model>
```

### ❌ Common mistakes

* `gpt-4o-mini` ❌
* `openrouter/auto` ❌ (breaks routing)
* `qwen/...` ❌ without prefix

---

# 🤖 5. Telegram Setup

1. Create bot via @BotFather
2. Get token

Add to config:

```json
"channels": {
  "telegram": {
    "bot_token": "YOUR_BOT_TOKEN"
  }
}
```

---

# 🌐 6. Launcher (Dashboard UI)

Run:

```bash
./picoclaw-launcher -public
```

Access:

```
http://<PI_IP>:18800/launcher-login
```

---

## 🔐 Fix Login Token Issue (IMPORTANT)

Launcher uses a **dynamic token** by default.

👉 Fix by setting static token:

---

# ⚙️ 7. Production Setup (systemd)

---

## 📄 Gateway Service

```bash
sudo nano /etc/systemd/system/picoclaw.service
```

```ini
[Unit]
Description=PicoClaw Gateway
After=network.target

[Service]
Type=simple
User=lucky
WorkingDirectory=/home/lucky
ExecStart=/home/lucky/picoclaw gateway
Restart=always
RestartSec=5

[Install]
WantedBy=multi-user.target
```

---

## 📄 Launcher Service

```bash
sudo nano /etc/systemd/system/picoclawbrowser.service
```

```ini
[Unit]
Description=PicoClaw Launcher
After=network.target

[Service]
Type=simple
User=lucky
WorkingDirectory=/home/lucky
ExecStart=/home/lucky/picoclaw-launcher -public
Restart=always
RestartSec=5
Environment=PICOCLAW_LAUNCHER_TOKEN=mysecuretoken123

[Install]
WantedBy=multi-user.target
```

---

## ▶️ Enable Services

```bash
sudo systemctl daemon-reload
sudo systemctl enable picoclaw.service
sudo systemctl enable picoclawbrowser.service
sudo systemctl start picoclaw.service
sudo systemctl start picoclawbrowser.service
```

---

# 🔍 8. Logs & Debugging

```bash
journalctl -u picoclaw.service -f
journalctl -u picoclawbrowser.service -f
```

---

# 🚨 9. Real-World Troubleshooting

---

## ❌ 401 Error (OpenRouter)

Cause:

* API key not sent

Fix:

* use correct model format:

```
openrouter/openai/gpt-4o-mini
```

---

## ❌ Launcher Login Failed

Cause:

* dynamic token

Fix:

```
Environment=PICOCLAW_LAUNCHER_TOKEN=yourtoken
```

---

## ❌ systemd Crash Loop

Fix:

```bash
./picoclaw gateway   # run manually first
```

---

## ❌ Context Window / 402 Error

Cause:

* too many tokens

Fix:

```json
"max_tokens": 2048
```

---

## ❌ Empty LLM Response

Cause:

* using `auto` model

Fix:

* use explicit model

---

# 🔒 10. Security Best Practices

* restrict Telegram access:

```json
"allow_from": ["YOUR_USER_ID"]
```

* move secrets to `.env` (recommended)
* avoid exposing launcher publicly without auth

---

# 🚀 11. Production Checklist

* [ ] Gateway runs without crash
* [ ] Launcher accessible
* [ ] Static token configured
* [ ] Logs clean
* [ ] max_tokens configured
* [ ] Correct model prefix
* [ ] Telegram working

---

# 🧠 12. Architecture Summary

```
User → Telegram → PicoClaw Agent → OpenRouter LLM
                      ↓
                Tools / Skills
                      ↓
                External Systems
```

---

# 🎯 Final Note

This setup gives you:

* Autonomous agent system
* Production deployment
* Real-time control interface

Perfect base for:

* TinyML integration
* IoT automation
* Multi-agent systems
