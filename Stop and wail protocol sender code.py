# Import the socket module for network communication
import socket
# IP address and port number of the sender
HOST = "127.0.0.1"
PORT = 8020
# Create a TCP socket
s = socket.socket()
# Allow reuse of the port after restarting the program
s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
# Bind the socket to the specified IP address and port
s.bind((HOST, PORT))
# Listen for one receiver connection
s.listen(1)
print("Waiting for receiver...")
# Accept the connection request from the receiver
c, address = s.accept()
print("Connection to", address, "established")
# Read the total number of frames from the user
total_frames = int(input("Enter total number of frames: "))
# Initial frame sequence number
sequence_number = 0
# Send all frames one by one
for frame_number in range(1, total_frames + 1):
 # Continue until the current frame is acknowledged
 while True:
 # Display and send the current frame
 print("Sending frame", frame_number, "-->", sequence_number)
 c.send(str(sequence_number).encode())
 # Wait for the acknowledgement for a maximum of 5 seconds
 c.settimeout(5)
 try:
 # Receive one-byte acknowledgement from the receiver
 ack = c.recv(1).decode()
print("ACK -->", ack)
 # Calculate the expected acknowledgement
 expected_ack = str(1 - sequence_number)
 # Check whether the correct acknowledgement was received
 if ack == expected_ack:
 # Change the sequence number between 0 and 1
 sequence_number = 1 - sequence_number
 # Move to the next frame
 break
 # This block executes if ACK is not received within 5 seconds
 except socket.timeout:
 print("Timeout")
 # The same frame will be sent again
 print("Sending frame again -->", sequence_number)
# Send 'E' to indicate the end of transmission
c.send(b"E")
print("All frames sent successfully")
# Close the connection socket
c.close()
s.close()
