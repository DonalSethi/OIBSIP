import socket
import threading

HOST = "127.0.0.1"
PORT = 5000


def receive_messages():
    while True:
        try:
            message = client.recv(1024).decode()

            if message:
                print("\n" + message)
                print("You: ", end="", flush=True)

        except:
            print("\nDisconnected from server.")
            break


client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect((HOST, PORT))

print("Connected to the chat server!")
print("Type your message and press Enter.")
print("Type 'exit' to leave.\n")

thread = threading.Thread(target=receive_messages)
thread.daemon = True
thread.start()

while True:
    message = input("You: ")

    if message.lower() == "exit":
        break

    client.send(message.encode())

client.close()
print("Disconnected.")