# Part A:
# 8 vertices
# 10 edges
# Direct neighbours of A - B, C, D
# Contains one cycle (B, E, F)

adj_list = {
    "A": ["B", "C"],
    "B": ["A", "D"],
    "C": ["A"],
    "D": ["B"],
    "E": ["B"]
}

def bfs(graph, start):
    visited = set()
    queue = [start]
    order = []

    while queue:
        vertex = queue.pop(0)
        if vertex not in visited:
            visited.add(vertex)
            order.append(vertex)
            queue.extend(neighbor for neighbor in graph[vertex] if neighbor not in visited)

    return order

print("BFS Traversal:", bfs(adj_list, "A"))

def dfs(graph, start, visited=None):
    if visited is None:
        visited = set()
    visited.add(start)
    order = [start]

    for neighbor in graph[start]:
        if neighbor not in visited:
            order.extend(dfs(graph, neighbor, visited))

    return order

print("DFS Traversal:", dfs(adj_list, "A"))


def add_edge(self, u, v):
    self.adj_list[u].append(v)
    self.adj_list[v].append(u)
    return self.adj_list

print("Adjacency List after adding edge (C, D):", add_edge(adj_list, "C", "D"))

def display(self):
    for vertex in self.adj_list:
        print(f"{vertex}: {self.adj_list[vertex]}")
        return self.adj_list


print("Adjacency List:", display())