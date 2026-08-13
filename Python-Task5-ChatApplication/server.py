import socket
import threading
from datetime import datetime

HOST = "127.0.0.1"
PORT = 5000

clients = []


def timestamp():
    return datetime.now().strftime("%H:%M:%S")


def broadcast(message, sender=None):
    for client in clients[:]:
        if client != sender:
            try:
                client.send(message.encode())
            except:
                clients.remove(client)


def handle_client(client):
    while True:
        try:
            message = client.recv(1024).decode()

            if not message:
                break

            message = f"[{timestamp()}] {message}"
            print(message)
            broadcast(message, client)

        except:
            break

    if client in clients:
        clients.remove(client)

    client.close()
    print(f"[{timestamp()}] A client disconnected.")


server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((HOST, PORT))
server.listen()

print(f"Chat server started on {HOST}:{PORT}")
print("Waiting for clients...")

while True:
    client, address = server.accept()

    clients.append(client)
    print(f"[{timestamp()}] Client connected: {address}")

    thread = threading.Thread(target=handle_client, args=(client,))
    thread.start()