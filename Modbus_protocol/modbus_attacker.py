from pymodbus.client import ModbusTcpClient
import time

def run_attack(name, func):
    print(f"\n--- Attaque: {name} ---")
    start = time.time()
    response = func()
    end = time.time()
    
    if response.isError():
        # Affiche le vrai code d'exception (ex: 2 pour Illegal Data Address)
        print(f"❌ ÉCHEC détecté (Exception Code: {response.exception_code})")
    else:
        # Tente d'afficher les registres si l'attaque a réussi à lire
        data = getattr(response, 'registers', 'Commande exécutée')
        print(f"✅ RÉUSSITE (Réponse: {data})")
    
    print(f"⏱️ Temps de réponse: {(end-start)*1000:.2f} ms")

client = ModbusTcpClient('127.0.0.1', port=5020)
if client.connect():
    # 1. Read Overflow : Demander 100 registres (seuls 10 existent)
    run_attack("Read Overflow", lambda: client.read_holding_registers(0, 100))

    # 2. Write Illegal : Écrire à une adresse inexistante
    run_attack("Write Illegal", lambda: client.write_register(999, 1234))

    # 3. Boundary Value : plus grande valeur sur 16 bits (au-delà, la trame ne peut pas être encodée)
    run_attack("Boundary Value", lambda: client.write_register(0, 65535))

    client.close()
else:
    print("❌ Impossible de se connecter au serveur. Lancez plc_server.py d'abord !")