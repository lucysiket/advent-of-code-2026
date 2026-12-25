from pprint import pprint

neighbours = {}

with open('day6input.txt', 'r') as file:
    for line in file:
        instruction = line.strip()
        seperated = instruction.replace("-", ",").split(",")
        first = seperated[0]

        for i in range(1, len(seperated)):
            current = seperated[i]
            neighbours.setdefault(first, []).append(current)
            neighbours.setdefault(current, []).append(first)

# Do a BFS from each corner, marking each node as visited by 1/2/3/4 of the corners
# The first node to be visited by all 4 is the centre
corners = [node for node, neighbour in neighbours.items() if len(neighbour) == 2]

visited_nodes = [{corners[0]: 1}, {corners[1]: 1}, {corners[2]: 1}, {corners[3]: 1}]
queues = [[corners[0]], [corners[1]], [corners[2]], [corners[3]]]
found = False

while queues != [[], [], [], []] and not found:
    # each corners individual BFS, clearing its queue
    for i in range(0, len(corners)):
        queue = queues[i].copy()
        queues[i] = []

        # nodes in queue for the search
        for node in queue:

            # first node where all corner BFS reach is the centre
            if visited_nodes[0].get(node, 0) != 0 and visited_nodes[1].get(node, 0) != 0 and visited_nodes[2].get(node, 0) != 0 and visited_nodes[3].get(node, 0) != 0:
                center = node
                found = True
                break

            if found:
                break

            # add its unvisited neighbours to the queue for next round
            for neighbour in neighbours[node]:
                # unvisited
                if visited_nodes[i].get(neighbour, 0) == 0:
                    queues[i].append(neighbour)
                    visited_nodes[i][neighbour] = 1

        if found:
            break

print(center)
# do a BFS from the middle, keep track of how up and down
# based on how many visited neighbours it has near it
visited = {center: 1}
queue = [center]

while queue != []:
    temp = queue.copy()
    queue = []
    
    for node in temp:

        # add neighbours to queue and mark as visited
        for neighbour in neighbours[node]:
            if visited.get(neighbour, 0) == 0:
                visited[neighbour] = 1
                queue.append(neighbour)