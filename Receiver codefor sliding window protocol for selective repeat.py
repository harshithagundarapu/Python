import socket
import time
import random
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
s.connect(("localhost", 1450))
print("Connected to sender.")
expected_frame = 1
received_frames = set()
ACK_LOSS_PROBABILITY = 0.2
while True:
 data = receive_line(s)
 if data is None:
 break
 frame = int(data)
 print("Received -->", frame)
if frame in received_frames:
 print("Duplicate frame received.")
 else:
 received_frames.add(frame)
 print("Frame", frame, "accepted.")
 if random.random() < ACK_LOSS_PROBABILITY:
 print("ACK lost for frame ->", frame)
 else:
 print("ACK sent -->", frame)
 s.sendall((str(frame) + "\n").encode())
 time.sleep(0.5)
s.close()
