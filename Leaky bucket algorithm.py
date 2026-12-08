print("Enter bucket size, outgoing rate, number of inputs and incoming size")
# Maximum capacity of the bucket
bucketsize = int(input())
# Number of packets/data units that can leave the bucket
# during each iteration
outgoing = int(input())
# Number of incoming inputs to be processed
n = int(input())
# Size of each incoming packet/input
incoming = int(input())
# Initially, the bucket is empty
store = 0
# Process the incoming packets until all inputs are completed
while n != 0:
 # Display the size of the incoming packet
print("Incoming size is", incoming)
 # Check whether the incoming packet can fit
 # in the available space of the bucket
 if incoming <= (bucketsize - store):
 # Add the incoming packet to the bucket
 store += incoming
 # Display the current bucket status
 print("Bucket buffer size is", store,
 "out of", bucketsize)
 else:
 # Calculate and display the number of packets
 # that cannot fit into the bucket
 print("Packet loss:", incoming - (bucketsize - store))
 # Fill the bucket to its maximum capacity
 store = bucketsize
 # Display the current bucket status
 print("Bucket buffer size is", store,
 "out of", bucketsize)
 # Send packets out at the fixed outgoing rate
 store -= outgoing
# Display the remaining packets in the bucket
 print("After outgoing:", store,
 "packets left out of", bucketsize,
 "in buffer")
 # Decrease the number of inputs by 1
 n = n - 1
