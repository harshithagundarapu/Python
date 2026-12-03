import socket
import time
# Receive exactly one message
# --------------------------------------------------
def receive_line(sock):
 data = b''
 while True:
 ch = sock.recv(1)
 if not ch:
 return None
 data += ch
 if ch == b'\n':
 break
 return data.decode().strip()
s = socket.socket()
# Bind socket
s.bind(("localhost", 1450))
# Listen for receiver
s.listen(1)
print("Waiting for receiver...")
# Accept connection
c, adr = s.accept()
print("Connected to:", adr)
# Input
# --------------------------------------------------
n = int(input("Enter number of frames: "))
N = int(input("Enter window size: "))
# Timeout for ACK
c.settimeout(5)
# Variables
# --------------------------------------------------
# First frame in the current window
base = 1
next_frame = 1
# Store acknowledged frames
acknowledged = set()
print("\n--- Selective Repeat Sliding Window ---")
# Continue until all frames are acknowledged
# --------------------------------------------------
while base <= n:
 # ----------------------------------------------
 # Send frames in the current window
 # ----------------------------------------------
 while next_frame < base + N and next_frame <= n:
 print("Frames sent ->", next_frame)
 c.sendall((str(next_frame) + "\n").encode())
 next_frame += 1
 time.sleep(0.5)
 # ----------------------------------------------
 # Receive ACK
 # ----------------------------------------------
 try:
data = receive_line(c)
 if data is None:
 break
 ack = int(data)
 # Ignore duplicate ACK
 if ack in acknowledged:
 continue
 print("Acknowledgement received ->", ack)
 # Store ACK
 acknowledged.add(ack)
 # ------------------------------------------
 # Move window forward
 # ------------------------------------------
 while base in acknowledged:
 base += 1
 except socket.timeout:
print("\nAcknowledgement timeout.")
 # ------------------------------------------
 # Selective Repeat:
 # retransmit ONLY unacknowledged frames
 # ------------------------------------------
 for frame in range(base, next_frame):
 if frame not in acknowledged:
 print("Retransmitting frame ->", frame)
 c.sendall((str(frame) + "\n").encode())
 time.sleep(0.5)
# --------------------------------------------------
# Transmission completed
# --------------------------------------------------
print("\nAll", n, "frames transmitted successfully.")
# Close sockets
c.close()
s.close()
