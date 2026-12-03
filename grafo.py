"""
grafo.py
Grafo não direcionado e ponderado representado por lista de adjacência.
Implementado do zero (sem bibliotecas de grafos).
"""


class Grafo:
    def __init__(self):
        self.coords = []      # coords[i] = (x, y) do vértice i
        self.adj = []         # adj[i] = lista de (vizinho, peso)

    def adicionar_vertice(self, x, y):
        self.coords.append((x, y))
        self.adj.append([])
        return len(self.coords) - 1   # id do novo vértice

    def existe_aresta(self, u, v):
        return any(viz == v for viz, _ in self.adj[u])

    def adicionar_aresta(self, u, v, peso):
        """Adiciona (u, v) e (v, u) — grafo não direcionado. Evita duplicatas."""
        if u == v or self.existe_aresta(u, v):
            return False
        self.adj[u].append((v, peso))
        self.adj[v].append((u, peso))
        return True

    def vizinhos(self, u):
        return self.adj[u]

    def num_vertices(self):
        return len(self.coords)

    def num_arestas(self):
        return sum(len(l) for l in self.adj) // 2

    def grau_medio(self):
        n = self.num_vertices()
        return (2 * self.num_arestas() / n) if n else 0.0

    def peso(self, u, v):
        for viz, p in self.adj[u]:
            if viz == v:
                return p
        return None

    def imprimir(self, limite=10):
        """Mostra a lista de adjacência (primeiros `limite` vértices)."""
        for i in range(min(limite, self.num_vertices())):
            viz = ", ".join(f"({v}, {p:.1f})" for v, p in self.adj[i])
            print(f"{i} -> {viz}")
        if self.num_vertices() > limite:
            print("...")
