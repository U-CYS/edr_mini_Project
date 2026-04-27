# 🧠⚡ SOC Simulator — Mini SIEM & EDR System

> 🚨 A fully functional **Security Operations Center (SOC) Simulator** that detects, correlates, and responds to cyber threats in real-time.

---

## 🌐 Overview

This project simulates how real-world SOC platforms like enterprise SIEM systems work by combining:

* 📡 Log Collection (Agents)
* 🧠 Detection Engine (Rule-Based)
* 🔗 Correlation Engine (Attack Chain Detection)
* 🚨 Alerting System
* 📊 Interactive Dashboard
* ⚡ Automated Response Engine

---

## 🎯 Key Features

### 🖥️ Endpoint Monitoring (EDR)

* Process monitoring (detect suspicious processes)
* Network monitoring (detect unusual connections)
* Real-time log generation

### 🧠 Detection Engine

* Rule-based threat detection
* Identifies:

  * Suspicious processes (e.g., PowerShell abuse)
  * Reverse shell activity (port 4444, etc.)

### 🔗 Correlation Engine (SOC-Level 🔥)

* Links multiple events into attack patterns
* Detects:

  * Reverse shell chains
  * Multi-stage attacks

### 🚨 Alert System

* Severity levels:

  * 🔴 High
  * 🟠 Medium
  * 🟢 Low
* Real-time alert generation

### 📊 Dashboard

* Live logs stream
* Alert visualization
* Clean SOC-style UI

### ⚡ Response Engine

* Simulated defensive actions:

  * Kill process
  * Block suspicious activity
  * Raise critical alerts

---

## 🏗️ Architecture

```
[ Agent ] → [ Log Ingestion ] → [ Detection Engine ]
                   ↓
            [ Correlation Engine ]
                   ↓
            [ Alert Manager ]
                   ↓
        [ Dashboard + Response ]
```

---

## 🧩 Project Structure

```
soc-system/
│
├── agent/
│   ├── agent.py
│   ├── process_monitor.py
│   ├── network_monitor.py
│   └── sender.py
│
├── server/
│   ├── app.py
│   ├── detection_engine.py
│   └── database.py
│
├── dashboard/
│   └── templates/
│       └── index.html
│
├── requirements.txt
└── README.md
```

---

## ⚙️ Installation

```bash
git clone https://github.com/U-cys/soc-simulator.git
cd soc-simulator
pip install -r requirements.txt
```

---

## ▶️ How to Run

### 1️⃣ Start Server

```bash
cd server
python app.py
```

### 2️⃣ Run Agent (New Terminal)

```bash
cd agent
python agent.py
```

### 3️⃣ Open Dashboard

```
http://127.0.0.1:5000
```

---

## 🧪 Attack Simulation

Test detection using:

* Run **PowerShell**
* Simulate suspicious commands
* Open unusual ports (e.g., 4444)

### Expected Output:

```
🚨 ALERT: Reverse Shell Detected
Host: PC-1
Severity: HIGH
```

## 🧠 Learning Outcomes

* SIEM Architecture
* EDR Concepts
* Threat Detection & Analysis
* Event Correlation
* SOC Workflow Simulation

---

## 🔥 Future Improvements

* ☁️ Cloud Deployment (AWS)
* 📡 Multi-Agent System
* 🧠 AI-Based Anomaly Detection
* 🔐 Authentication System
* 📊 Advanced Analytics Dashboard

---

## 👨‍💻 Author

**Your Name**
🎓 BS Cyber Security Student
🔗 LinkedIn: https://linkedin.com/in/ucys

---

## ⭐ Show Your Support

If you like this project:

🌟 Star this repo
🍴 Fork it
📢 Share with others

---

## ⚠️ Disclaimer

This project is built for educational and ethical purposes only.
Do not use it for unauthorized or malicious activities.

---

# 💣 "Think like an attacker. Defend like a SOC analyst."
