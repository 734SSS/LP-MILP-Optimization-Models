#graph mantığı
graph = {
    "A":["B","C"],
    "B":["D","A"],
    "C":["A","D"],
    "D":["B","C"]
}

graph_with_weight = {
    "A":{
        "B":5,
        "C":2
    },
    "B":{
        "A":5
    },
    "C":{
        "A":2
    }
}

#grafta gezme

for node in graph:
    print(node, "->", graph[node])

for neighbor in graph["A"]:
    print(neighbor)


#BFS
from collections import deque

graph = {
    "A": ["B", "C"],
    "B": ["D", "E"],
    "C": ["F"],
    "D": [],
    "E": ["F"],
    "F": []
}

queue = deque(["A"])
visited = set()

while queue:
    node = queue.popleft()

    if node not in visited:
        print(node)
        visited.add(node)

        for neighbor in graph[node]:
            if neighbor not in visited:
                queue.append(neighbor)

print("Visited:", visited)


#DFS
graph = {
    "A": ["B", "C"],
    "B": ["D", "E"],
    "C": ["F"],
    "D": [],
    "E": [],
    "F": []
}

stack = ["A"]
visited = set()

while stack:
    node = stack.pop()

    if node not in visited:
        print(node)
        visited.add(node)

        for neighbor in reversed(graph[node]):
            stack.append(neighbor)



def dfs(node):
    if node not in visited:
        print(node)
        visited.add(node)

        for i in graph[node]:
            dfs(i)


#dijkstra
graph = {
    "A": {"B": 4, "C": 2},
    "B": {"D": 5},
    "C": {"B": 1, "D": 8},
    "D": {}
}

başlangıç = "A"
bitiş = "D"


def dijkstra(graph, başlangıç, bitiş):

    distance = {}
    for node in graph:
        distance[node] = float("inf")

    distance[başlangıç] = 0

    adaylar = [başlangıç]

    while adaylar:


        güçlü_aday = adaylar[0]

        for i in adaylar:
            if distance[i] < distance[güçlü_aday]:
                güçlü_aday = i

        adaylar.remove(güçlü_aday)

        for neighbor, cost in graph[güçlü_aday].items():

            new_distance = distance[güçlü_aday] + cost

            if new_distance < distance[neighbor]:

                distance[neighbor] = new_distance

                if neighbor not in adaylar:
                    adaylar.append(neighbor)

    print(distance)
    print("En kısa maliyet:", distance[bitiş])


dijkstra(graph, başlangıç, bitiş)

