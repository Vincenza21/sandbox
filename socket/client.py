import socket

#1. Creazione della socket
s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

#2. Connessione al server remoto
remote_ip = '127.0.0.1' 
remote_port = 8888
s.connect((remote_ip, remote_port)) #parametri

while True: #ciclo infinito
    #3. Invio messaggio
    msg = input('>> ').strip()
    s.sendall(msg.encode()) #per codificare (encode)
    if msg == "end":
        break

#5. Chiusura del socket
s.close #chiude la connessione