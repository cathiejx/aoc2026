import re

connections = [[] for _ in range(2027)]
remaining = []
counter = 41

with open("day6_input.txt") as numbers:
    for line in numbers:
        split = re.split(r"\W+", str(line))

        first = int(split[0])
        if first not in remaining:
            remaining.append(first)
        
        for i in range(1,len(split)):
            number = split[i]

            if (number!="") and (int(number) not in remaining):
                remaining.append(int(number))
            
            if (number!="") and (int(number) not in connections[first]):
                connections[first].append(int(number))
                connections[int(number)].append(first)

from collections import deque


def distance(graph, start):
    distances = {start:0}
    queue = deque([start])

    while queue:
        i = queue.popleft()

        for adj in connections[i]:
            if adj not in distances:
                distances[adj]=distances[i]+1
                queue.append(adj)

    return distances

dist = distance(connections, 2026)
print(dist[1])
print(dist[2])
print(dist[3])

    
