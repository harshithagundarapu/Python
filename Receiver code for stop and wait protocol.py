import socket
# IP address and port number of the sender
HOST = "127.0.0.1"
PORT = 8020
# Create a TCP socket
s = socket.socket()
# Connect to the sender
s.connect((HOST, PORT))
print("Connected to sender")
# The receiver initially expects frame 0
expected_frame = 0
# Continuously receive frames
while True:
msg = s.recv(1).decode()
 # Stop when the sender closes the connection
 # or sends the end-of-transmission character
 if not msg or msg == "E":
 print("All frames received successfully")
 break
 # Convert the received frame sequence number into an integer
 frame = int(msg)
 print("Received -->", frame)
 # Check whether the expected frame was received
 if frame == expected_frame:
 # Change the expected sequence number between 0 and 1
 expected_frame = 1 - expected_frame
 else:
 # The same frame was received again because of retransmission
 print("Duplicate frame received")
 # Send the next expected frame number as acknowledgement
 print("Sending ACK -->", expected_frame)
 # Convert the ACK to bytes and send it to the sender
 s.send(str(expected_frame).encode())
# Close the receiver socket
s.close()
print("Receiver closed")
