
import socket
import threading

# Server configuration
HOST = "127.0.0.1"
PORT = 5000

# Create client socket
client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# Connect to server
client.connect((HOST, PORT))

# Enter username
username = input("Enter your username: ")

# Send username to server
client.send(username.encode("utf-8"))


# Receive messages from server
def receive_messages():
    while True:
        try:
            message = client.recv(1024).decode("utf-8")

            if not message:
                break

            print("\n" + message)

        except:
            print("Connection closed.")
            client.close()
            break


# Send messages to server
def send_messages():
    while True:
        try:
            message = input()

            if message.lower() == "exit":
                client.close()
                break

            client.send(message.encode("utf-8"))

        except:
            print("Unable to send message.")
            break


# Create receiving thread
receive_thread = threading.Thread(
    target=receive_messages
)

receive_thread.daemon = True
receive_thread.start()

# Start sending messages
send_messages()

