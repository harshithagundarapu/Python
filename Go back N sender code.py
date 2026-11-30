import socket
import time
HOST = "127.0.0.1"
PORT = 8020
# Create the sender socket
server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
# Bind the socket to the address
server.bind((HOST, PORT))
# Wait for the receiver
server.listen(1)
print("Waiting for receiver...")
connection, address = server.accept()
print("Connection established with:", address)
# Read protocol parameters
total_frames = int(input("Enter total number of frames: "))
window_size = int(input("Enter window size: "))
base = 0
while base < total_frames:
 # Find the last frame in the current window
 window_end = min(base + window_size, total_frames)
 print("\nCurrent window:", list(range(base, window_end)))
 # Send all frames in the current window
 for frame in range(base, window_end):
 print("Sending frame -->", frame)
 connection.sendall(f"{frame}\n".encode())
 time.sleep(0.5)
 try:
 # Wait for acknowledgement
 connection.settimeout(5)
 ack = connection.recv(1024).decode().strip()
 if ack:
 ack_number = int(ack)
 print("ACK received -->", ack_number)
 # ACK represents the next expected frame
 base = ack_number
except socket.timeout:
 print("Timeout!")
 print("Go Back to frame -->", base)
 print("Retransmitting the current window...")
# Inform receiver that transmission is complete
connection.sendall(b"END\n")
print("\nAll frames transmitted successfully.")
connection.close()
server.close()
