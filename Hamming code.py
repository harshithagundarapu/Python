data = [0] * 8
received = [0] * 8
print("Enter 4 data bits one by one:")
data[3] = int(input())
data[5] = int(input())
data[6] = int(input())
data[7] = int(input())
data[1] = data[3] ^ data[5] ^ data[7]
data[2] = data[3] ^ data[6] ^ data[7]
data[4] = data[5] ^ data[6] ^ data[7]
print("\nEncoded Hamming code is:")
for i in range(1, 8):
 print(data[i], end="")
print("\n\nEnter the 7 received bits one by one:")
for i in range(1, 8):
 received[i] = int(input())
p1 = received[1] ^ received[3] ^ received[5] ^ received[7]
p2 = received[2] ^ received[3] ^ received[6] ^ received[7]
p4 = received[4] ^ received[5] ^ received[6] ^ received[7]
error_position = p4 * 4 + p2 * 2 + p1
if error_position == 0:
 print("\nNo error in received data.")
else:
 print("\nError detected at position", error_position)
