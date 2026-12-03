"""
visualizacao.py
Duas formas de visualizar o ambiente:

1) mapa_ascii(): desenho em texto no terminal, no estilo da Figura 1 do
   enunciado (borda +---+, '#' = obstáculo, S = início, G = objetivo).
   Opcionalmente mostra os vértices do PRM ('.') e o caminho ('*').

2) desenhar(): figura com matplotlib (obstáculos, zona proibida para o centro
   do robô, roadmap, caminho e o robô 2x2 ao longo do caminho).
"""
import math

import matplotlib
matplotlib.use("Agg")  # salva em arquivo sem precisar de janela
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle


# ----------------------------------------------------------------------
# 1) Mapa em texto (estilo Figura 1)
# ----------------------------------------------------------------------
def mapa_ascii(mapa, grafo=None, caminho=None, mostrar_vertices=False, escala=2):
    """
    Cada coluna de texto representa `escala` unidades em x e cada linha
    2*escala unidades em y (caracteres de terminal são ~2x mais altos que
    largos, assim o desenho fica com a proporção certa).

    Com escala=2 (padrão): 50 colunas x 25 linhas para um mapa 100x100.
    Com escala=1: 100 colunas x 50 linhas (mais detalhado).

    Legenda: '#' obstáculo | '.' vértice do PRM | '*' caminho | S início | G objetivo
    """
    dx, dy = escala, 2 * escala
    cols = math.ceil(mapa.largura / dx)
    linhas = math.ceil(mapa.altura / dy)
    tela = [[" "] * cols for _ in range(linhas)]

    def celula(x, y):
        c = min(int(x / dx), cols - 1)
        l = min(int(y / dy), linhas - 1)
        return linhas - 1 - l, c          # linha 0 = topo (y alto)

    # obstáculos: célula marcada se o seu centro está dentro de um obstáculo
    for l in range(linhas):
        for c in range(cols):
            yc = (linhas - 1 - l + 0.5) * dy
            xc = (c + 0.5) * dx
            if mapa.dentro_obstaculo((xc, yc)):
                tela[l][c] = "#"

    if grafo is not None and mostrar_vertices:
        for (x, y) in grafo.coords:
            l, c = celula(x, y)
            if tela[l][c] == " ":
                tela[l][c] = "."

    if grafo is not None and caminho:
        for i in range(len(caminho) - 1):
            a, b = grafo.coords[caminho[i]], grafo.coords[caminho[i + 1]]
            passos = max(1, int(math.dist(a, b) / (escala / 2)))
            for t in range(passos + 1):
                al = t / passos
                l, c = celula(a[0] + al * (b[0] - a[0]), a[1] + al * (b[1] - a[1]))
                tela[l][c] = "*"

    l, c = celula(*mapa.inicio)
    tela[l][c] = "S"
    l, c = celula(*mapa.objetivo)
    tela[l][c] = "G"

    borda = "+" + "-" * cols + "+"
    return "\n".join([borda] + ["|" + "".join(lin) + "|" for lin in tela] + [borda])


# ----------------------------------------------------------------------
# 2) Figura com matplotlib
# ----------------------------------------------------------------------
def _robo(ax, p, lado, cor, alpha=1.0, z=5):
    """Desenha o robô como um quadrado lado x lado centrado em p."""
    ax.add_patch(Rectangle((p[0] - lado / 2, p[1] - lado / 2), lado, lado,
                           facecolor=cor, edgecolor="black", linewidth=0.6,
                           alpha=alpha, zorder=z))


def desenhar(mapa, grafo=None, caminhos=None, titulo="", arquivo=None):
    """
    caminhos: lista de (lista_de_vertices, cor, rotulo)
    """
    fig, ax = plt.subplots(figsize=(7, 7))
    ax.set_xlim(0, mapa.largura)
    ax.set_ylim(0, mapa.altura)
    ax.set_aspect("equal")
    ax.set_title(titulo)
    m = mapa.margem

    for o in mapa.obstaculos:
        # zona onde o CENTRO do robô não pode ficar (obstáculo inflado de robo/2)
        ax.add_patch(Rectangle((o["x"] - m, o["y"] - m), o["largura"] + 2 * m,
                               o["altura"] + 2 * m, facecolor="none",
                               edgecolor="#c0392b", linestyle="--", linewidth=0.7))
        ax.add_patch(Rectangle((o["x"], o["y"]), o["largura"], o["altura"],
                               color="#444444", alpha=0.85))

    if grafo is not None:
        for u in range(grafo.num_vertices()):
            x1, y1 = grafo.coords[u]
            for v, _ in grafo.vizinhos(u):
                if u < v:
                    x2, y2 = grafo.coords[v]
                    ax.plot([x1, x2], [y1, y2], color="#9db4d6", linewidth=0.6, zorder=1)
        ax.scatter([c[0] for c in grafo.coords], [c[1] for c in grafo.coords],
                   s=8, color="#2b5c9e", zorder=2)

    for caminho, cor, rotulo in (caminhos or []):
        if caminho:
            pts = [grafo.coords[i] for i in caminho]
            ax.plot([p[0] for p in pts], [p[1] for p in pts], color=cor,
                    linewidth=2.5, label=rotulo, zorder=3)
            # "pegadas" do robô 2x2 ao longo do caminho
            for i in range(len(pts) - 1):
                a, b = pts[i], pts[i + 1]
                n = max(1, int(math.dist(a, b) / 6))
                for t in range(n):
                    al = t / n
                    _robo(ax, (a[0] + al * (b[0] - a[0]), a[1] + al * (b[1] - a[1])),
                          mapa.robo, cor, alpha=0.45, z=4)

    _robo(ax, mapa.inicio, mapa.robo, "green")
    _robo(ax, mapa.objetivo, mapa.robo, "red")
    ax.annotate("S", mapa.inicio, xytext=(4, 4), textcoords="offset points",
                fontweight="bold", color="green")
    ax.annotate("G", mapa.objetivo, xytext=(-12, -12), textcoords="offset points",
                fontweight="bold", color="red")
    if caminhos:
        ax.legend(loc="upper left", fontsize=8)

    if arquivo:
        fig.savefig(arquivo, dpi=120, bbox_inches="tight")
    plt.close(fig)
