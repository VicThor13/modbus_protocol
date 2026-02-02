Here is the professional, restructured version of your **README.md** in English. I have polished the technical terminology to ensure it sounds academic and authoritative for your submission.

---

# 🛡️ Modbus TCP Security Analysis Lab

This repository implements a Modbus TCP simulation environment designed to reproduce and analyze critical vulnerabilities identified in **Table 4** of the reference paper:

> *Attacking Modbus: Analysis and Improvement of the Security of Modbus Protocol.*

---

## 📋 Project Overview

The objective is to demonstrate the lack of native security mechanisms in the Modbus protocol (no authentication or strict validation) through three distinct attack scenarios:

1. **Read Overflow**: Attempting to read more registers than available to test boundary handling.
2. **Illegal Writes**: Attempting to write to non-existent or restricted register addresses.
3. **Input Fuzzing**: Injecting out-of-range 16-bit values to verify data validation logic.

---

## 🚀 Quick Start (Docker / Linux)

### 1. Initialize the Environment

Install dependencies (`pymodbus`), networking tools, and configure directory structures:

```bash
chmod +x setup.sh && ./setup.sh

```

### 2. Launch the PLC Simulator

Start the Modbus Slave (PLC) simulator. It is recommended to run this in a dedicated terminal:

```bash
python3 plc_server.py

```

### 3. Execute the Attack Suite

Run the offensive scripts in a separate terminal to observe the PLC's response and exception generation:

```bash
python3 attack_suite.py

```

---

## 📊 Experimental Results

Experiments conducted in a virtualized Ubuntu 24.04 environment.

| Scenario | Modbus Exception | Avg. Latency | Status |
| --- | --- | --- | --- |
| **Normal Traffic** | *None* | **1.14 ms** | ✅ Baseline |
| **Read Overflow** | `02` (Illegal Addr) | **452.30 ms** | ⚠️ DoS Risk |
| **Write Illegal** | `02` (Illegal Addr) | **2.45 ms** | 🛡️ Rejected |
| **Input Fuzzing** | `03` (Illegal Val) | **1.88 ms** | 🛡️ Rejected |

---

## 📂 Repository Structure

* `plc_server.py`: Modbus TCP Server simulator (configured with 10 Holding Registers).
* `attack_suite.py`: Automated exploit script covering all 3 scenarios.
* `setup.sh`: Automated environment and dependency installation script.
* `pcaps/`: Directory containing raw network captures of the exception frames.
* `results.md`: In-depth analysis of hex dumps and timing deviations.

---

## 🛡️ Remediation Recommendations

Based on the experimental findings, the following security layers are recommended:

* **Modbus/TLS**: Implementing the port 802 standard to provide authentication and encryption.
* **Network Segmentation**: Isolating ICS traffic and using Deep Packet Inspection (DPI) to filter unauthorized function codes.
* **Intrusion Detection**: Monitoring for high-frequency exception codes which indicate scanning or fuzzing activity.