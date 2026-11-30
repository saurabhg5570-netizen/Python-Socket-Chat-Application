
import socket
import threading

# Server configuration
HOST = "127.0.0.1"
PORT = 5000

# Store connected clients and usernames
clients = []
usernames = []

# Lock for thread-safe client management
lock = threading.Lock()


# Send message to all connected clients
def broadcast(message, sender=None):
    with lock:
        connected_clients = clients.copy()

    for client in connected_clients:
        if client != sender:
            try:
                client.send(message)
            except OSError:
                pass


# Handle communication with each client
def handle_client(client, address):

    username = None

    try:
        # Receive username
        username = client.recv(1024).decode("utf-8").strip()

        if not username:
            return

        # Check duplicate username
        with lock:
            if username in usernames:
                client.send("Username already taken!".encode("utf-8"))
                return

            clients.append(client)
            usernames.append(username)

        print(f"{username} joined the chat!")

        broadcast(
            f"{username} joined the chat!".encode("utf-8"),
            sender=client
        )

        # Receive messages continuously
        while True:

            message = client.recv(1024)

            if not message:
                break

            decoded_message = message.decode("utf-8").strip()

            # Handle exit command
            if decoded_message.lower() == "/exit":
                break

            if decoded_message:
                print(f"{username}: {decoded_message}")

                broadcast(
                    f"{username}: {decoded_message}".encode("utf-8"),
                    sender=client
                )

    except (ConnectionResetError, OSError):
        print(f"Connection lost: {address}")

    finally:

        # Remove client from connected lists
        removed = False

        with lock:
            if client in clients:
                index = clients.index(client)
                clients.pop(index)
                usernames.pop(index)
                removed = True

        client.close()

        if removed and username:
            print(f"{username} left the chat!")

            broadcast(
                f"{username} left the chat!".encode("utf-8")
            )


# Start server
def start_server():

    server = socket.socket(
        socket.AF_INET,
        socket.SOCK_STREAM
    )

    server.setsockopt(
        socket.SOL_SOCKET,
        socket.SO_REUSEADDR,
        1
    )

    try:
        server.bind((HOST, PORT))
        server.listen()

        print(f"Server running on {HOST}:{PORT}")
        print("Waiting for clients...")

        while True:

            client, address = server.accept()

            print(f"Connected with {address}")

            thread = threading.Thread(
                target=handle_client,
                args=(client, address)
            )

            thread.start()

    except KeyboardInterrupt:
        print("\nServer shutting down...")

    finally:
        server.close()


if __name__ == "__main__":
    start_server()
