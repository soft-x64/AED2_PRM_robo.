"""
experimentos.py
Executa o PRM + buscas para N = 50, 100, 200, 500 com o mesmo mapa
e imprime a tabela de resultados.
"""
import time

from mapa import Mapa
from prm import construir_prm
from buscas import bfs, dfs


def rodar_experimentos(seed, k=5, valores_n=(50, 100, 200, 500), robo=2):
    mapa = Mapa(seed, robo=robo).gerar()
    linhas = []
    for n in valores_n:
        t0 = time.perf_counter()
        grafo, s, g = construir_prm(mapa, n=n, k=k)
        t_constr = time.perf_counter() - t0
        rb, rd = bfs(grafo, s, g), dfs(grafo, s, g)
        linhas.append({
            "N": n,
            "vertices": grafo.num_vertices(),
            "arestas": grafo.num_arestas(),
            "grau_medio": grafo.grau_medio(),
            "caminho": rb["encontrou"],
            "bfs_visit": rb["visitados"],
            "dfs_visit": rd["visitados"],
            "bfs_tam": rb["vertices_caminho"],
            "dfs_tam": rd["vertices_caminho"],
            "bfs_dist": rb["distancia"],
            "dfs_dist": rd["distancia"],
            "t_constr": t_constr,
            "t_bfs": rb["tempo"],
            "t_dfs": rd["tempo"],
        })
    return linhas


def imprimir_tabela(linhas):
    cab = (f"{'N':>4} {'Vért':>5} {'Arest':>6} {'Grau':>5} {'Cam?':>5} "
           f"{'BFSvis':>7} {'DFSvis':>7} {'CamBFS':>7} {'CamDFS':>7} "
           f"{'DistBFS':>8} {'DistDFS':>8} {'tPRM(s)':>8} {'tBFS(ms)':>9} {'tDFS(ms)':>9}")
    print(cab)
    print("-" * len(cab))
    for l in linhas:
        print(f"{l['N']:>4} {l['vertices']:>5} {l['arestas']:>6} {l['grau_medio']:>5.2f} "
              f"{'sim' if l['caminho'] else 'não':>5} {l['bfs_visit']:>7} {l['dfs_visit']:>7} "
              f"{l['bfs_tam']:>7} {l['dfs_tam']:>7} {l['bfs_dist']:>8.1f} {l['dfs_dist']:>8.1f} "
              f"{l['t_constr']:>8.3f} {l['t_bfs']*1000:>9.3f} {l['t_dfs']*1000:>9.3f}")


if __name__ == "__main__":
    import sys
    seed = int(sys.argv[1]) if len(sys.argv) > 1 else 101
    imprimir_tabela(rodar_experimentos(seed))
