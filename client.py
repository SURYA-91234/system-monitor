
import socket

# Create a TCP socket
client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# Connect to the server
client.connect(("127.0.0.1", 5000))


while True:
    message = input("You: ")

    if message.lower() == "exit":
        break

    client.sendall(message.encode())

    response = client.recv(1024)
    print("Server:", response.decode())

client.close()
