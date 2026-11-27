# Function for Sender
def sender(data):
 print("\n**** SENDER SIDE ****")
 # Convert binary strings to decimal and calculate sum
 total = sum(int(x, 2) for x in data)
 print("Sum (Decimal):", total)
 print("Sum (Binary):", bin(total)[2:])
 # Calculate checksum (1's complement)
 checksum = ~total
 print("Checksum (Decimal):", checksum)
 print("Checksum (Binary):", bin(checksum & 0xFF)[2:].zfill(8))
 return checksum
# Function for Receiver
def receiver(data, checksum):
 print("\n**** RECEIVER SIDE ****")
total = sum(int(x, 2) for x in data)
 print("Sum (Decimal):", total)
 print("Sum (Binary):", bin(total)[2:])
 total += checksum
 result = ~total
 print("Final Checksum (Decimal):", result)
 print("Final Checksum (Binary):", bin(result & 0xFF)[2:].zfill(8))
 if result == 0:
 print("\nNo Error Detected.")
 else:
 print("\nError Detected.")
# Main Program
n = int(input("Enter number of binary values: "))
data = []
print("Enter binary numbers:")
for i in range(n):
 binary = input(f"Binary {i+1}: ")
 data.append(binary)
checksum = sender(data)
receiver(data, checksum)
