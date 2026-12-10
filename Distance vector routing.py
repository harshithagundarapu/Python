INF = float("inf")
# Define the subnet graph using a dictionary.
# Each node contains its directly connected neighbors and delays.
#
# Graph links:
# A -- B = 12
# A -- C = 9
# A -- D = 4
# B -- C = 1
# C -- D = 2
graph = {
 "A": {"B": 12, "C": 9, "D": 4},
 "B": {"A": 12, "C": 1},
 "C": {"A": 9, "B": 1, "D": 2},
 "D": {"A": 4, "C": 2}
}
def print_routing_tables(nodes, distance, next_hop, iteration):
 # Display the current iteration number.
 print(f"\nROUTING TABLES AFTER ITERATION {iteration}")
 print("=" * 48)
 # Print the routing table for every source node.
 for source in nodes:
 print(f"\nRouting Table at Node {source}")
 print("-" * 42)
 # Print the table column headings.
 print(f"{'Destination':<15}{'Delay':<12}{'Next Hop'}")
 # Display the route from the source to each destination.
 for destination in nodes:
 # Obtain the current minimum delay.
 delay = distance[source][destination]
 # Obtain the next hop used to reach the destination.
 hop = next_hop[source][destination]
if delay == INF:
 delay = "INF"
 # Display a dash when no next hop is available.
 if hop is None:
 hop = "-"
 # Print one routing-table entry.
 print(f"{destination:<15}{str(delay):<12}{hop}")
# This function implements the Distance Vector Routing algorithm.
def distance_vector_routing(graph):
 # Get all node names from the graph.
 nodes = list(graph.keys())
 # Create the distance table.
 # Initially, every destination is considered unreachable.
 distance = {
 source: {
 destination: INF for destination in nodes
 }
for source in nodes
 }
 # Create the next-hop table.
 # Initially, the next hop for every destination is unknown.
 next_hop = {
 source: {
 destination: None for destination in nodes
 }
 for source in nodes
 }
 # Initialize the routing tables.
 for source in nodes:
 # The distance from a node to itself is zero.
 distance[source][source] = 0
 # A node is its own next hop when the destination is itself.
 next_hop[source][source] = source
 # Add all directly connected neighbors to the routing table.
 for neighbor, link_delay in graph[source].items():
distance[source][neighbor] = link_delay
 # The directly connected neighbor is the next hop.
 next_hop[source][neighbor] = neighbor
 # Print the initial routing tables.
 # Iteration 0 contains only direct-link information.
 print_routing_tables(nodes, distance, next_hop, 0)
 # Initialize the iteration counter.
 iteration = 0
 # Continue exchanging distance vectors until convergence.
 while True:
 # Move to the next iteration.
 iteration += 1
 # This variable records whether any route is updated.
 updated = False
 # Copy the previous distance tables.
 # This ensures every node uses information from the
 # previous iteration during the current update.
 old_distance = {
node: distance[node].copy()
 for node in nodes
 }
 # Process every node as a source node.
 for source in nodes:
 # Examine every directly connected neighbor.
 for neighbor, link_delay in graph[source].items():
 # Check routes to all possible destinations.
 for destination in nodes:
 # If the neighbor cannot reach the destination,
 # it cannot provide a route to the source node.
 if old_distance[neighbor][destination] == INF:
 continue
 # Calculate the total delay through the neighbor.
 #
 # New delay =
 # delay from source to neighbor
 # + neighbor's delay to destination
 new_delay = (
 link_delay
+ old_distance[neighbor][destination]
 )
 # Check whether the new route has a smaller delay.
 if new_delay < distance[source][destination]:
 # Update the minimum delay.
 distance[source][destination] = new_delay
 # The selected neighbor becomes the next hop.
 next_hop[source][destination] = neighbor
 # Record that a routing-table entry changed.
 updated = True
 # Print the routing tables after the current iteration.
 print_routing_tables(
 nodes,
 distance,
 next_hop,
 iteration
 )
 # If no routing entry was updated, all nodes have found
 # their minimum-delay paths, so the algorithm can stop.
if not updated:
 print("\nThe routing tables have converged.")
 break
# Start the Distance Vector Routing algorithm.
distance_vector_routing(graph)
