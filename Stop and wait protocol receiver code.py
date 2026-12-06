import socket
HOST = "127.0.0.1"
PORT = 8020
s = socket.socket()
s.connect((HOST, PORT))
print("Connected to sender")
expected_frame = 0
while True:
 msg = s.recv(1).decode()
 if not msg or msg == "E":
 print("All frames received successfully")
 break
 frame = int(msg)
 print("Received -->", frame)
 if frame == expected_frame:
 expected_frame = 1 - expected_frame
 else:
 print("Duplicate frame received")
 print("Sending ACmsg = s.recv(1).decode()K -->", expected_frame)
 s.send(str(expected_frame).encode())
 s.close()
 print("Receiver closed")
