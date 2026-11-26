import socket

#1. Creazione della socket
s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

local_host = "" #oppure local_host = "0.0.0.0" che significa "qualsiasi interfaccia"
local_port = 8888
#2. Binding -> associare la socket all'IP e alla porta
s.bind((local_host, local_port))
print(f'Socket creata e associata a 127.0.0.1:{local_port}')

#3. Ascolto (listen) #il sistema operativo si mette in ascolto per vedere se qualcuno vuole entrare in quella porta
s.listen(10)
print('Socket in ascolto')

#4. Accettare la connessione
print('Attesa')
conn, addr = s.accept() #questo meccanismo crea un'altra socket in automatico = conn --> che rappresenta una connessione
ip_remote = addr[0] #addr ristiuito è una lista
port_remote = str(addr[1]) #lo convertiamo in stringa
print(f'Connessione da {ip_remote}:{port_remote}')

#5. Ricezione del messaggio
while True:
    msg = conn.recv(4096).strip().decode() #per decodificare ed emilinare eventuali spazi
    if msg == 'end':
        break
    print(msg)

#6. Chiusura delle socket
conn.close()
s.close()