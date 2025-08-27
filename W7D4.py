#Nell'esercizio di oggi dobbiamo scrivere un programma che invii un certo numero di pacchetti UDP


#come prima cosa importiamo i moduli che ci servono
import sys
import socket
import random
import time
#creiamo una funzione if 
if len(sys.argv) != 4:
    print("Usage: python esercizio.py <ip> <porta> <numero_pacchetti>")
    sys.exit(254)
#prendiamo i parametri da linea di comando
ip    = sys.argv[1]
porta = sys.argv[2]
npack = int(sys.argv[3])

# creiamo il socket UDP   
s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
s.connect((ip, int(porta)))
# creiamo una funzione for per inviare i pacchetti
for i in range(npack):
    packet = random.randbytes(1024)  # 1 KB packet
    s.send(packet)
    print(f"Inviato pacchetto {i + 1}/{npack} a {ip}:{porta}")
    #usiamo la funzione time.sleep per simulare un ritardo casuale tra l'invio di ogni pacchetto
    time_casuale = random.randint(0, 100)  # Ritardo casuale tra 0 e 0.1 secondi
    time_casuale = float(time_casuale) / 1000.0
    print(f"Ritardo casuale di {time_casuale:.2f} secondi prima dell'invio del pacchetto {i + 1}")
    time.sleep(time_casuale)  # Converti in secondi
#chiudiamo il socket
s.close()
print("Tutti i pacchetti sono stati inviati.")