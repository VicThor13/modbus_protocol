import pymodbus
from pymodbus.server import StartTcpServer
from pymodbus.datastore import ModbusSequentialDataBlock, ModbusSlaveContext, ModbusServerContext

def run_server():
    # Simulation : 10 registres (adresse 0)
    # 5 à 22°C (Temp), 5 à 50 bar (Pression)
    block = ModbusSequentialDataBlock(0, [22]*5 + [50]*5)
    store = ModbusSlaveContext(hr=block, zero_mode=True)
    context = ModbusServerContext(slaves=store, single=True)

    print(f"🔍 Diagnostic : Pymodbus version {pymodbus.__version__}")
    print("🚀 Serveur PLC lancé sur 127.0.0.1:5020...")
    
    # Dans la v3.1.3, StartTcpServer gère sa propre boucle si on ne passe pas par asyncio.run
    StartTcpServer(context=context, address=("127.0.0.1", 5020))

if __name__ == "__main__":
    try:
        run_server()
    except KeyboardInterrupt:
        print("\n🛑 Serveur arrêté.")