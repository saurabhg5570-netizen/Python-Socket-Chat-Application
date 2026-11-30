
import socket
import threading

# Server configuration
HOST = "127.0.0.1"
PORT = 5000

# Create client socket
client = socket.socket(
    socket.AF_INET,
    socket.SOCK_STREAM
)

try:
    # Connect to server
    client.connect((HOST, PORT))

    print("Connected to chat server!")

    # Enter username
    username = input("Enter your username: ").strip()

    if not username:
        print("Username cannot be empty.")
        client.close()
        raise SystemExit

    # Send username
    client.send(username.encode("utf-8"))

    # Receive server response
    response = client.recv(1024).decode("utf-8")

    if response == "Username already taken!":
        print(response)
        client.close()
        raise SystemExit

    print("Welcome to the chat!")
    print("Type your message and press Enter.")
    print("Type 'exit' to leave the chat.\n")

except ConnectionRefusedError:
    print("Server is not running. Please start server.py first.")
    raise SystemExit

except OSError as error:
    print("Connection error:", error)
    raise SystemExit


# Receive messages from server
def receive_messages():

    while True:

        try:
            message = client.recv(1024)

            if not message:
                print("\nServer disconnected.")
                break

            print("\n" + message.decode("utf-8"))

        except OSError:
            break


# Send messages to server
def send_messages():

    while True:

        try:
            message = input()

            if message.lower() == "exit":

                client.send("/exit".encode("utf-8"))

                print("You left the chat.")
                client.close()
                break

            if message.strip():
                client.send(message.encode("utf-8"))

        except (ConnectionResetError, OSError):
            print("Unable to send message. Connection closed.")
            break


# Start receiving messages in background
receive_thread = threading.Thread(
    target=receive_messages,
    daemon=True
)

receive_thread.start()

# Start sending messages
send_messages()
