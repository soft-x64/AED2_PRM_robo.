"""
prm.py
Probabilistic Roadmap (PRM) simplificado:
  1. amostra N pontos livres;
  2. adiciona S e G como vértices;
  3. para cada vértice, busca os k vizinhos mais próximos;
  4. cria a aresta se o segmento for livre (peso = distância euclidiana).
"""
import math
import random

from grafo import Grafo


def amostrar_pontos(mapa, n, rng):
    """Gera N pontos aleatórios em região livre."""
    pontos = []
    while len(pontos) < n:
        p = (rng.uniform(0, mapa.largura), rng.uniform(0, mapa.altura))
        if mapa.ponto_livre(p):
            pontos.append(p)
    return pontos


def k_vizinhos_mais_proximos(grafo, i, k):
    """Retorna os índices dos k vértices mais próximos de i (força bruta)."""
    xi, yi = grafo.coords[i]
    dists = []
    for j, (xj, yj) in enumerate(grafo.coords):
        if j != i:
            dists.append((math.hypot(xj - xi, yj - yi), j))
    dists.sort()
    return [(j, d) for d, j in dists[:k]]


def construir_prm(mapa, n=100, k=5, seed=None):
    """
    Constrói o roadmap. Retorna (grafo, id_S, id_G).
    O seed do PRM é separado do mapa para manter a reprodutibilidade.
    """
    rng = random.Random(mapa.seed if seed is None else seed)
    grafo = Grafo()

    id_s = grafo.adicionar_vertice(*mapa.inicio)
    id_g = grafo.adicionar_vertice(*mapa.objetivo)
    for p in amostrar_pontos(mapa, n, rng):
        grafo.adicionar_vertice(*p)

    for i in range(grafo.num_vertices()):
        for j, dist in k_vizinhos_mais_proximos(grafo, i, k):
            if grafo.existe_aresta(i, j):
                continue
            if mapa.segmento_livre(grafo.coords[i], grafo.coords[j]):
                grafo.adicionar_aresta(i, j, dist)

    return grafo, id_s, id_g
