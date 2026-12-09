INF = float("inf")
def search_min(length, visited, n):
 minimum = INF
 vertex = -1
 for i in range(n):
 if not visited[i] and length[i] < minimum:
 minimum = length[i]
 vertex = i
 return vertex
n = int(input("Enter No of Vertices: "))
graph = []
print("Enter the adjacency matrix:")
for _ in range(n):
 graph.append(list(map(int, input().split())))
source = int(input("Enter Source node: "))
visited = [False] * n
length = [INF] * n
previous = [-1] * n
length[source] = 0
for _ in range(n):
 vertex = search_min(length, visited, n)
 if vertex == -1:
 break
 visited[vertex] = True
 for i in range(n):
 if graph[vertex][i] != 0 and not visited[i]:
 new_length = length[vertex] + graph[vertex][i]
 if new_length < length[i]:
 length[i] = new_length
 previous[i] = vertex
print("\nSource:", source)
print("Destination\tLength\tShortest path")
for i in range(n):
 if i == source:
 continue
 if length[i] == INF:
 print(f"{i}\t\tINF\tNo path")
 continue
 route = []
 vertex = i
 while vertex != -1:
 route.append(vertex)
 vertex = previous[vertex]
 route.reverse()
 print(f"{i}\t\t{length[i]}\t{' -> '.join(map(str, route))}")
