
import socket
import threading

# Server configuration
HOST = "127.0.0.1"
PORT = 5000

# Store connected clients
clients = []
usernames = []

# Lock prevents simultaneous changes to client lists
lock = threading.Lock()


# Send message to all connected clients
def broadcast(message):
    with lock:
        for client in clients:
            try:
                client.send(message)
            except:
                pass


# Handle communication with one client
def handle_client(client):
    username = ""

    try:
        username = client.recv(1024).decode("utf-8")

        with lock:
            clients.append(client)
            usernames.append(username)

        print(f"{username} joined the chat!")

        broadcast(f"{username} joined the chat!".encode("utf-8"))

        while True:
            message = client.recv(1024)

            if not message:
                break

            print(f"{username}: {message.decode('utf-8')}")

            broadcast(f"{username}: ".encode("utf-8") + message)

    except:
        pass

    finally:
        with lock:
            if client in clients:
                index = clients.index(client)
                clients.remove(client)
                usernames.pop(index)

        client.close()

        if username:
            print(f"{username} left the chat.")
            broadcast(f"{username} left the chat!".encode("utf-8"))


# Start the server
def start_server():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    server.bind((HOST, PORT))
    server.listen()

    print(f"Server is running on {HOST}:{PORT}")
    print("Waiting for clients...")

    while True:
        client, address = server.accept()

        print(f"Connected with {address}")

        thread = threading.Thread(
            target=handle_client,
            args=(client,)
        )

        thread.start()


start_server()
