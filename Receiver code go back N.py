import socket
HOST = "127.0.0.1"
PORT = 8020
# Create the receiver socket
receiver = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
# Connect to the sender
receiver.connect((HOST, PORT))
print("Connected to sender.")
expected_frame = 0
buffer = ""
while True:
 # Receive data from the sender
 data = receiver.recv(1024).decode()
 if not data:
 break
 buffer += data
 # Process each complete message
 while "\n" in buffer:
 message, buffer = buffer.split("\n", 1)
 # Stop when the END message is received
 if message == "END":
 print("\nAll frames received successfully.")
 receiver.close()
 exit()
 frame = int(message)
 print("Frame received -->", frame)
 if frame == expected_frame:
print("Frame accepted")
 expected_frame += 1
 else:
 print(
 "Frame discarded; expected frame -->",
 expected_frame
 )
 # Send cumulative acknowledgement
 print("Sending cumulative ACK -->", expected_frame)
 receiver.sendall(str(expected_frame).encode())
