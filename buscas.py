"""
buscas.py
BFS, DFS, reconstrução de caminho por predecessores e custo do caminho.
"""
import time
from collections import deque


def reconstruir_caminho(pred, origem, destino):
    """Volta de destino até origem seguindo os predecessores."""
    if destino not in pred:
        return []
    caminho = []
    atual = destino
    while atual is not None:
        caminho.append(atual)
        atual = pred[atual]
    caminho.reverse()
    return caminho if caminho[0] == origem else []


def custo_caminho(grafo, caminho):
    """Soma dos pesos (distância euclidiana) das arestas do caminho."""
    return sum(grafo.peso(caminho[i], caminho[i + 1]) for i in range(len(caminho) - 1))


def _resultado(nome, grafo, ordem, pred, origem, destino, t0):
    caminho = reconstruir_caminho(pred, origem, destino)
    return {
        "algoritmo": nome,
        "encontrou": bool(caminho),
        "ordem_visita": ordem,
        "visitados": len(ordem),
        "caminho": caminho,
        "vertices_caminho": len(caminho),
        "distancia": custo_caminho(grafo, caminho) if caminho else float("inf"),
        "tempo": time.perf_counter() - t0,
    }


def bfs(grafo, origem, destino):
    t0 = time.perf_counter()
    pred = {origem: None}
    ordem = []
    fila = deque([origem])
    while fila:
        u = fila.popleft()
        ordem.append(u)
        if u == destino:
            break
        for v, _ in grafo.vizinhos(u):
            if v not in pred:          # 'pred' também funciona como conjunto de descobertos
                pred[v] = u
                fila.append(v)
    return _resultado("BFS", grafo, ordem, pred, origem, destino, t0)


def dfs(grafo, origem, destino):
    """DFS iterativa com pilha (evita estouro de recursão com N grande)."""
    t0 = time.perf_counter()
    pred = {origem: None}
    visitado = set()
    ordem = []
    pilha = [origem]
    while pilha:
        u = pilha.pop()
        if u in visitado:
            continue
        visitado.add(u)
        ordem.append(u)
        if u == destino:
            break
        # empilha em ordem reversa para visitar na ordem da lista de adjacência
        for v, _ in reversed(grafo.vizinhos(u)):
            if v not in visitado:
                pred[v] = u
                pilha.append(v)
    return _resultado("DFS", grafo, ordem, pred, origem, destino, t0)
