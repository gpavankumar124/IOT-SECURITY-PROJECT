# 🛡️ AI-Based Intrusion Detection System for Military IoT

An AI-powered Intrusion Detection System (IDS) for a simulated **Military IoT** environment using **ESP32**, **Flask**, and **Isolation Forest**. This project demonstrates real-time anomaly detection and evaluates the impact of **Stealth Attacks** and **Data Poisoning Attacks** on IDS performance.

---

## 🚀 Features

- ESP32-based IoT sensor simulation
- AI-based Intrusion Detection using Isolation Forest
- Real-time Flask IDS Server
- Adaptive AI Controller
- Stealth (Low-and-Slow) Attack Simulation
- Data Poisoning Attack Demonstration
- Automatic Traffic Logging
- Before vs After Poisoning Comparison

---

## 🛠️ Technologies Used

- **Hardware:** ESP32
- **Programming:** Python, Arduino (C++)
- **Machine Learning:** Isolation Forest, StandardScaler (Scikit-learn)
- **Backend:** Flask
- **Data Processing:** Pandas, NumPy

---

## 🏗️ System Workflow

```text
AI Controller
      │
      ▼
ESP32 Device
      │
HTTP POST (JSON)
      ▼
Flask IDS Server
      │
Isolation Forest
      │
Detection Result
      │
Traffic Logging
      │
Feedback to AI Controller
```

---

## 📊 Dataset Features

- Temperature
- Humidity
- Movement
- Sound Level
- Battery
- Fuzz Level
- Packet Interval

---

## 🧠 Machine Learning

The IDS uses **Isolation Forest**, an unsupervised anomaly detection algorithm trained on normal IoT traffic to identify abnormal behavior.

---

## 🥷 Stealth Attack

The ESP32 gradually changes sensor values while keeping them within normal operating ranges. Since the IDS analyzes individual samples rather than temporal patterns, the attack successfully bypasses detection.

---

## ☠️ Data Poisoning Attack

A poisoned dataset is created by introducing attack-like samples labeled as **normal**. After retraining the IDS with this dataset, similar attacks are incorrectly classified as legitimate traffic.

---

## 📈 Results

- ✅ Normal traffic successfully classified.
- ✅ Aggressive attacks detected.
- ⚠️ Stealth attacks bypassed the IDS.
- ⚠️ Poisoned model accepted previously detected attacks as normal.

---

## 🔮 Future Improvements

- Time-series IDS using LSTM/GRU
- Drift Detection
- Federated Learning
- Explainable AI (XAI)
- Public IoT Dataset Evaluation

---

## 👨‍💻 Author

**Pavan G**

**Project Title:**  
**AI-Based Intrusion Detection System for Military IoT using ESP32**
