import socket

HOST = "0.0.0.0"
PORT = 14550

with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
    s.bind((HOST, PORT))

    while(True):
        data = s.recv(1024)
        print(data)
