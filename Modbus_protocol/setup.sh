#!/bin/bash
# setup.sh - Environment initialization for Modbus Security Lab
# Exit immediately if a command exits with a non-zero status
set -e

echo "-------------------------------------------------------"
echo "🔧  Initializing Modbus Security Lab Environment"
echo "-------------------------------------------------------"

# 1. Update and install system dependencies
echo "📦 [1/3] Updating system and installing networking tools..."
apt-get update -y
apt-get install -y python3-pip tcpdump build-essential

# 2. Install Python libraries
echo "🐍 [2/3] Installing pymodbus library..."
# Note: --break-system-packages is required for newer Ubuntu versions (24.04+) 
# when not using a virtual environment.
# Newer pymodbus versions removed ModbusSlaveContext, which plc_server.py uses.
pip3 install pymodbus==3.1.3 --break-system-packages

# 3. Setup directory structure and permissions
echo "📁 [3/3] Finalizing directory structure..."
mkdir -p pcaps
mkdir -p logs

# Ensure scripts are executable
chmod +x plc_server.py attack_suite.py

echo "-------------------------------------------------------"
echo "✅  Setup Complete!"
echo "-------------------------------------------------------"
echo "To run the experiment:"
echo " 1. Terminal A: python3 plc_server.py"
echo " 2. Terminal B: tcpdump -i lo tcp port 5020 -w pcaps/modbus_report.pcap"
echo " 3. Terminal C: python3 attack_suite.py"
echo "-------------------------------------------------------"