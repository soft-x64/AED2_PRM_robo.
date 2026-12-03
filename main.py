"""
main.py
Fluxo: gerar mapa -> validar -> PRM -> BFS/DFS -> comparar -> visualizar.

Exemplos:
    python main.py
    python main.py --seed 102 --n 200 --k 8
    python main.py --inicio 10 10 --objetivo 90 80
    python main.py --experimentos
    python main.py --escala 1          # mapa em texto mais detalhado (100 colunas)
"""
import argparse
import os
import time

from mapa import Mapa
from prm import construir_prm
from buscas import bfs, dfs
from visualizacao import desenhar, mapa_ascii
from experimentos import rodar_experimentos, imprimir_tabela


def main():
    ap = argparse.ArgumentParser(description="Planejamento de caminhos com PRM + BFS/DFS")
    ap.add_argument("--seed", type=int, default=101)
    ap.add_argument("--n", type=int, default=100, help="número de amostras do PRM")
    ap.add_argument("--k", type=int, default=5, help="número de vizinhos mais próximos")
    ap.add_argument("--inicio", type=float, nargs=2, default=(5, 5))
    ap.add_argument("--objetivo", type=float, nargs=2, default=(95, 95))
    ap.add_argument("--robo", type=float, default=2, help="lado do robô quadrado")
    ap.add_argument("--escala", type=int, default=2,
                    help="unidades do mapa por coluna no desenho em texto (1 ou 2)")
    ap.add_argument("--saida", default="imagens")
    ap.add_argument("--experimentos", action="store_true",
                    help="roda também a tabela com N = 50, 100, 200, 500")
    args = ap.parse_args()

    os.makedirs(args.saida, exist_ok=True)

    # 1) Mapa
    mapa = Mapa(args.seed, inicio=tuple(args.inicio), objetivo=tuple(args.objetivo),
                robo=args.robo).gerar()
    print(f"Seed: {args.seed} | robô {args.robo:g}x{args.robo:g} | "
          f"mapa válido obtido na tentativa {mapa.tentativas}")
    for i, o in enumerate(mapa.obstaculos):
        print(f"  obstáculo {i}: {o}")
    print("\nMapa gerado:")
    print(mapa_ascii(mapa, escala=args.escala))

    # 2) PRM
    t0 = time.perf_counter()
    grafo, s, g = construir_prm(mapa, n=args.n, k=args.k)
    t_prm = time.perf_counter() - t0
    print(f"\nPRM: N={args.n}, k={args.k} -> {grafo.num_vertices()} vértices, "
          f"{grafo.num_arestas()} arestas, grau médio {grafo.grau_medio():.2f} "
          f"({t_prm:.3f}s)")
    print("Lista de adjacência (amostra):")
    grafo.imprimir(limite=5)

    # 3) Buscas
    rb = bfs(grafo, s, g)
    rd = dfs(grafo, s, g)

    print("\nComparação BFS x DFS")
    print(f"{'Métrica':<24}{'BFS':>12}{'DFS':>12}")
    print(f"{'Encontrou caminho?':<24}{str(rb['encontrou']):>12}{str(rd['encontrou']):>12}")
    print(f"{'Vértices visitados':<24}{rb['visitados']:>12}{rd['visitados']:>12}")
    print(f"{'Vértices no caminho':<24}{rb['vertices_caminho']:>12}{rd['vertices_caminho']:>12}")
    print(f"{'Distância total':<24}{rb['distancia']:>12.2f}{rd['distancia']:>12.2f}")
    print(f"{'Tempo (ms)':<24}{rb['tempo']*1000:>12.3f}{rd['tempo']*1000:>12.3f}")
    print(f"\nCaminho BFS: {rb['caminho']}")
    print(f"Caminho DFS: {rd['caminho']}")

    textos = {
        "mapa": mapa_ascii(mapa, escala=args.escala),
        "prm": mapa_ascii(mapa, grafo, mostrar_vertices=True, escala=args.escala),
        "bfs": mapa_ascii(mapa, grafo, rb["caminho"], escala=args.escala),
        "dfs": mapa_ascii(mapa, grafo, rd["caminho"], escala=args.escala),
    }
    print("\nVértices do PRM ('.'):")
    print(textos["prm"])
    print("\nCaminho BFS ('*'):")
    print(textos["bfs"])
    print("\nCaminho DFS ('*'):")
    print(textos["dfs"])
    with open(os.path.join(args.saida, "mapas_texto.txt"), "w", encoding="utf-8") as f:
        for nome, txt in textos.items():
            f.write(f"== {nome.upper()} ==\n{txt}\n\n")
    if not rb["encontrou"]:
        print("\nO PRM não conectou S e G. Tente aumentar --n ou --k.")

    # 4) Imagens
    desenhar(mapa, titulo=f"Mapa (seed {args.seed})",
             arquivo=os.path.join(args.saida, "1_mapa.png"))
    desenhar(mapa, grafo, titulo=f"PRM (N={args.n}, k={args.k})",
             arquivo=os.path.join(args.saida, "2_prm.png"))
    desenhar(mapa, grafo, [(rb["caminho"], "orange", "BFS")],
             titulo="Caminho BFS", arquivo=os.path.join(args.saida, "3_bfs.png"))
    desenhar(mapa, grafo, [(rd["caminho"], "purple", "DFS")],
             titulo="Caminho DFS", arquivo=os.path.join(args.saida, "4_dfs.png"))
    print(f"\nImagens salvas em {args.saida}/")

    # 5) Experimentos (opcional)
    if args.experimentos:
        print("\nExperimentos (mesmo mapa, k fixo):")
        imprimir_tabela(rodar_experimentos(args.seed, k=args.k, robo=args.robo))


if __name__ == "__main__":
    main()
