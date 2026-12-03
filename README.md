# Trabalho Prático II – AED II
## Planejamento de Caminhos para Robôs Móveis com Grafos e PRM Simplificado

**Status:** versão parcial funcional (entrega de acompanhamento).

### Integrantes
- Júlio Augusto
- Luiz Gustavo
- Adriano Monteiro

### Seed utilizada
- `101` (alterar com `--seed`)

### Dependências
- Python 3.8+
- matplotlib (`pip install matplotlib`)

### Como executar
```bash
python main.py                          # seed 101, N=100, k=5
python main.py --seed 102 --n 200 --k 8
python main.py --inicio 10 10 --objetivo 90 80
python main.py --experimentos           # também gera a tabela N = 50, 100, 200, 500
python main.py --escala 1               # mapa em texto mais detalhado (100 colunas)
python main.py --robo 3                 # muda o tamanho do robô
python experimentos.py 101              # só a tabela
```
O programa desenha o mapa no terminal no estilo da Figura 1 do enunciado:
```
+--------------------------------------------------+
|       ######                                  G  |
|                         ########         ########|
|             ########    ######   #########       |
|  S                                               |
+--------------------------------------------------+
```
Legenda: `#` obstáculo, `.` vértice do PRM, `*` caminho, `S` início, `G` objetivo.

As imagens são salvas em `imagens/` (mapa, PRM, caminho BFS, caminho DFS) e os
mapas em texto em `imagens/mapas_texto.txt`.

### Robô 2×2
O robô é um quadrado 2×2 e sua posição (x, y) é o centro do quadrado. Para
verificar colisão, cada obstáculo é aumentado em 1 unidade (metade do robô) para
todos os lados (espaço de configuração); se o centro do robô fica fora desse
retângulo aumentado, o robô inteiro fica fora do obstáculo. O centro também
precisa ficar a pelo menos 1 unidade das bordas do mapa. Nas imagens, essa zona
proibida aparece tracejada em vermelho e o robô é desenhado ao longo do caminho.

### Organização
| Arquivo | Conteúdo |
|---|---|
| `mapa.py` | geração do ambiente e obstáculos, ponto livre, colisão de segmento, validação S→G em grade |
| `grafo.py` | grafo não direcionado e ponderado com lista de adjacência |
| `prm.py` | amostragem, k vizinhos mais próximos, criação das arestas |
| `buscas.py` | BFS, DFS, reconstrução do caminho, custo do caminho |
| `visualizacao.py` | desenho do mapa, roadmap e caminhos (matplotlib) |
| `experimentos.py` | execução com vários N e tabela de métricas |
| `main.py` | fluxo principal e parâmetros de linha de comando |

### O que já está pronto
- [x] Mapa 100×100 com 10 obstáculos aleatórios (8–20) e seed configurável
- [x] Obstáculos não cobrem S nem G e ficam dentro dos limites
- [x] Validação do mapa (BFS em grade auxiliar; regenera se não houver caminho)
- [x] Amostragem do PRM + S e G como vértices
- [x] k vizinhos mais próximos e verificação de colisão por pontos intermediários
- [x] Lista de adjacência própria com pesos euclidianos
- [x] BFS e DFS com ordem de visita, nº de visitados, caminho e custo
- [x] Robô 2×2 considerado na colisão (pontos, arestas e validação do mapa)
- [x] Visualização em texto (estilo Figura 1) e com matplotlib
- [x] Tabela de experimentos (N = 50, 100, 200, 500)

### Pendente
- [ ] Relatório e respostas das questões de análise
- [ ] Gráficos dos experimentos (ex.: arestas × N)
- [ ] Experimentos variando k
- [ ] (Opcional) Dijkstra e comparação BFS × DFS × Dijkstra
