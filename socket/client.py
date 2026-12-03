#Client
import socket

# 1. Creazione della socket
s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# 2. Connessione al server remoto
remote_ip = '127.0.0.1'
remote_port = 8000
s.connect((remote_ip, remote_port))

# 3. Invio messaggio
while True:
    inviato = False
    while inviato == False:
        msg = input('>> ').strip()
        if msg!='':
            s.sendall(msg.encode())
            inviato = True
            if msg == 'exit':
                break

# 4. Ricezione messaggio
    msg2 = s.recv(4096).strip()
    msg2 = msg2.decode()
    if msg2 == 'exit':
        break
    if msg2 == '':
         break
    print(f'Risposta server: {msg2}')

# 5. Chiusura del socket
print(f'Chiusura comunicazione')
s.close()