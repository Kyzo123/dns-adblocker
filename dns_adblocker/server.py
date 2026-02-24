
import socket


HOST = '0.0.0.0'  # Server's IP address
PORT = 5053
def start_server():
    # Initialize UDP socket
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)


    print("DNS Server running on 127.0.0.1:5353")


    # Bind the socket to the address and port
    sock.bind((HOST, PORT))


    # Listen for incoming DNS requests and print any received data
    while True:
        data, addr = sock.recvfrom(1024)
        print(f"Received {len(data)} bytes from {addr}")
