import heapq

def algorithm(graph, source):
    distance = {}

    for node in graph:
        distance[node] = float('inf')

    distance[source] = 0

    values = []
    heapq.heappush(values, (0, source))

    while values:
        curr_dist, u = heapq.heappop(values)

        if curr_dist > distance[u]:
            continue

        for v, weight in graph[u]:
            if distance[u] + weight < distance[v]:
                distance[v] = distance[u] + weight
                heapq.heappush(values, (distance[v], v))

    return distance