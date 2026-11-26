import socket

#1. Creazione della socket
s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

#2. Connessione al server remoto
remote_ip = '127.0.0.1' 
remote_port = 8888
s.connect((remote_ip, remote_port)) #parametri

msg = input('>> ').strip()
while(msg != 'end'):
    #3. Invio messaggio
    s.sendall(msg.encode()) #per codificare (encode)
    msg = input('>> ').strip()

#5. Chiusura del socket
s.close #chiude la connessione