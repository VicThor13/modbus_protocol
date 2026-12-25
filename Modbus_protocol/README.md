# 🛡️ Modbus TCP Security Analysis Lab

This repository implements a Modbus TCP simulation environment designed to reproduce and analyze critical vulnerabilities identified in **Table 4** of the reference paper:

> *Attacking Modbus: Analysis and Improvement of the Security of Modbus Protocol.*

---

## 📋 Project Overview

The objective is to demonstrate the lack of native security mechanisms in the Modbus protocol (no authentication) through three distinct scenarios:

1. **Read Overflow**: Attempting to read more registers than available to test boundary handling.
2. **Illegal Writes**: Attempting to write to non-existent or restricted register addresses.
3. **Boundary Value Write**: Writing the largest 16-bit value (65535) to a register that holds a temperature.

---

## 🚀 Quick Start (Docker / Linux)

### 1. Initialize the Environment

Install dependencies (`pymodbus` 3.1.3, the version this lab was written for), networking tools, and configure directory structures:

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

Values read from `pcaps/modbus_report.pcap`. Each scenario was sent once, over the loopback interface, so the response times are only indicative.

| Scenario | Request | Response | Time |
| --- | --- | --- | --- |
| **Normal Traffic** | Read 5 registers | Data returned | 0.19 ms |
| **Read Overflow** | Read 1000 registers | Exception `03` (Illegal Data Value) | 0.27 ms |
| **Illegal Write** | Write register 999 | Exception `02` (Illegal Data Address) | 0.12 ms |
| **Boundary Value** | Write 65535 to register 0 | **Accepted** | 0.15 ms |

* The invalid requests are rejected, with no measurable slowdown.
* The real problem is the last line: anyone who can reach the PLC can overwrite a temperature with an absurd value, without authentication. In the capture, the first normal read already returns 65535 in register 0, left there by an earlier run.
* A read of up to 125 registers returns `02` instead (the size is valid but the addresses do not exist). Above 125, the protocol limit, it returns `03`. `modbus_attacker.py` shows the first case.

---

## 📂 Repository Structure

* `plc_server.py`: Modbus TCP Server simulator (configured with 10 Holding Registers).
* `attack_suite.py`: Automated exploit script covering all 3 scenarios.
* `modbus_attacker.py`: Shorter variant, with a 100-register read.
* `setup.sh`: Automated environment and dependency installation script.
* `pcaps/`: Directory containing raw network captures of the exception frames.
* `results.md`: Analysis of the captured frames.

---

## 🛡️ Remediation Recommendations

Based on the experimental findings, the following security layers are recommended:

* **Modbus/TLS**: Implementing the port 802 standard to provide authentication and encryption.
* **Network Segmentation**: Isolating ICS traffic and using Deep Packet Inspection (DPI) to filter unauthorized function codes.
* **Intrusion Detection**: Monitoring for high-frequency exception codes which indicate scanning or fuzzing activity.