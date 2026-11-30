
# Python Socket Programming Chat Application

A real-time chat application developed using Python Socket Programming.

## About the Project

This project demonstrates client-server communication using TCP sockets.
Multiple clients can connect to a central server and exchange messages
in real time.

## Technologies Used

- Python
- Socket Programming
- TCP/IP
- Multithreading

## Features

- Client-server communication
- Multiple client connections
- Real-time message broadcasting
- Username identification
- Separate sending and receiving threads

## Project Structure

Python-Chat-Application/
├── server.py
├── client.py
└── README.md

## How to Run

### 1. Start the Server

Open a terminal and execute:

python server.py

### 2. Start the First Client

Open another terminal and execute:

python client.py

Enter your username.

### 3. Start Another Client

Open a third terminal and execute:

python client.py

Enter another username.

Now both clients can exchange messages.

## Exit the Chat

Type `exit` in the client terminal to leave the chat.

## Learning Outcomes

- Understanding TCP socket communication
- Learning client-server architecture
- Using Python threading
- Handling multiple client connections
