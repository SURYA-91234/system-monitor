import socket
import threading

def handle_client(client_socket, client_address):
    print(f"Connected: {client_address}")

    try:
        while True:
            data = client_socket.recv(1024)

            if not data:
                break

            message = data.decode()
            print(f"Client {client_address}: {message}")

            response = f"Server received: {message}"
            client_socket.sendall(response.encode())

    except ConnectionResetError:
        print(f"Client disconnected unexpectedly: {client_address}")

    except OSError as error:
        print(f"Socket error: {error}")

    finally:
        client_socket.close()
        print(f"Connection closed: {client_address}")


server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind(("127.0.0.1", 5000))
server.listen()
server.settimeout(1.0)

print("Server listening for connections...")
try:
    while True:
        try:
            client_socket, client_address = server.accept()

        except socket.timeout:
            continue

        client_thread = threading.Thread(
            target=handle_client,
            args=(client_socket, client_address)
        )
        client_thread.start()

except KeyboardInterrupt:
    print("\nShutting down server...")

finally:
    server.close()
    print("Server stopped.")