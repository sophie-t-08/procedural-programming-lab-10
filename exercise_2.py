# Part A:
# 8 vertices
# 10 edges
# Direct neighbours of A - B, C, D
# Contains one cycle (B, E, F)


class Graph:
    def __init__(self):
        self.adj_list = {
            "A": ["B", "C"],
            "B": ["A", "D"],
            "C": ["A"],
            "D": ["B"],
            "E": ["B"]
            }
        
    def bfs(self, start):
        visited = set()
        queue = [start]
        order = []

        while queue:
            vertex = queue.pop(0)
            if vertex not in visited:
                visited.add(vertex)
                order.append(vertex)
                queue.extend(neighbor for neighbor in self.adj_list[vertex] if neighbor not in visited)
            return order

    def dfs(self, start, visited=None):
        if visited is None:
            visited = set()
        visited.add(start)
        order = [start]

        for neighbor in self.adj_list[start]:
            if neighbor not in visited:
                order.extend(self.dfs(neighbor, visited))
        return order


    def add_edge(self, u, v):
        self.adj_list[u].append(v)
        self.adj_list[v].append(u)
        return self.adj_list

    def display(self):
        for vertex in self.adj_list:
            print(f"{vertex}: {self.adj_list[vertex]}")
            return self.adj_list

graph = Graph()

print("BFS Traversal:", graph.bfs("A"))
print("DFS Traversal:", graph.dfs("A"))
print("Adjacency List after adding edge (C, D):", graph.add_edge("C", "D"))
print("Adjacency List:", graph.display())