import time
from pymodbus.client import ModbusTcpClient
import logging

# Configuration du logging pour voir les trames si besoin
# logging.basicConfig()
# log = logging.getLogger()
# log.setLevel(logging.DEBUG)

def run_experiment():
    client = ModbusTcpClient('localhost', port=5020)
    client.connect()
    
    print("--- Phase 1: Baseline Monitoring ---")
    start = time.perf_counter()
    res = client.read_holding_registers(0, 5)
    end = time.perf_counter()
    latency = (end - start) * 1000
    print(f"Normal Read (0-4): {res.registers if not res.isError() else 'Error'}")
    print(f"Latency: {latency:.2f} ms\n")

    print("--- Phase 2: Read Overflow Attack (Sec 5.4) ---")
    start = time.perf_counter()
    # Demande de 1000 registres (dépasse la limite du serveur)
    res = client.read_holding_registers(0, 1000)
    end = time.perf_counter()
    latency = (end - start) * 1000
    if res.isError():
        print(f"Attack Success: Received Exception Code {res.exception_code}")
        print(f"Latency: {latency:.2f} ms (Timeout/Processing Delay)\n")

    print("--- Phase 3: Write Illegal Address (Sec 5.5) ---")
    start = time.perf_counter()
    res = client.write_register(999, 1) # Adresse inexistante
    end = time.perf_counter()
    latency = (end - start) * 1000
    if res.isError():
        print(f"Attack Success: Received Exception Code {res.exception_code}")
        print(f"Latency: {latency:.2f} ms\n")

    print("--- Phase 4: Input Fuzzing (Sec 5.6) ---")
    start = time.perf_counter()
    # Injection d'une valeur limite 16-bit
    res = client.write_register(0, 65535) 
    end = time.perf_counter()
    latency = (end - start) * 1000
    if res.isError():
        print(f"Attack Success: Received Exception Code {res.exception_code}")
    else:
        print("Value accepted (Check PLC validation logic)")
    print(f"Latency: {latency:.2f} ms\n")

    client.close()

if __name__ == "__main__":
    run_experiment()