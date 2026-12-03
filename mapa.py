"""
mapa.py
Geração do ambiente 2D, obstáculos retangulares, teste de pontos livres,
verificação de colisão de segmentos e validação do mapa (S -> G) em grade.

O robô é um quadrado de lado `robo` (padrão 2x2). A posição (x, y) do robô é o
centro desse quadrado. Para testar colisão, cada obstáculo é "inflado" em
robo/2 para todos os lados (espaço de configuração): se o centro do robô estiver
fora do obstáculo inflado, o quadrado 2x2 inteiro está fora do obstáculo.
"""
import math
import random
from collections import deque


class Mapa:
    def __init__(self, seed, largura=100, altura=100, inicio=(5, 5), objetivo=(95, 95),
                 qtd_obstaculos=10, tam_min=8, tam_max=20, robo=2):
        self.seed = seed
        self.largura = largura
        self.altura = altura
        self.inicio = inicio
        self.objetivo = objetivo
        self.qtd_obstaculos = qtd_obstaculos
        self.tam_min = tam_min
        self.tam_max = tam_max
        self.robo = robo
        self.margem = robo / 2   # metade do lado do robô
        self.obstaculos = []
        self.tentativas = 0  # quantos mapas foram gerados até achar um válido
        self.rng = random.Random(seed)

    # ------------------------------------------------------------------
    # Geração
    # ------------------------------------------------------------------
    def _gerar_obstaculo(self):
        """Gera um retângulo que cabe no ambiente e não cobre S nem G."""
        while True:
            w = self.rng.randint(self.tam_min, self.tam_max)
            h = self.rng.randint(self.tam_min, self.tam_max)
            x = self.rng.randint(0, self.largura - w)
            y = self.rng.randint(0, self.altura - h)
            obs = {"x": x, "y": y, "largura": w, "altura": h}
            # o robô 2x2 parado em S ou G não pode encostar no obstáculo
            if (not self._dentro(obs, self.inicio, self.margem) and
                    not self._dentro(obs, self.objetivo, self.margem)):
                return obs

    def gerar(self, max_tentativas=1000):
        """Gera mapas até obter um em que exista caminho livre entre S e G."""
        if not (self.ponto_livre(self.inicio, ignorar_obstaculos=True) and
                self.ponto_livre(self.objetivo, ignorar_obstaculos=True)):
            raise ValueError("S e G precisam caber o robô inteiro dentro do mapa.")
        for tentativa in range(1, max_tentativas + 1):
            self.obstaculos = [self._gerar_obstaculo() for _ in range(self.qtd_obstaculos)]
            if self.existe_caminho_grade():
                self.tentativas = tentativa
                return self
        raise RuntimeError("Não foi possível gerar um mapa válido.")

    # ------------------------------------------------------------------
    # Testes geométricos
    # ------------------------------------------------------------------
    @staticmethod
    def _dentro(obs, p, margem=0.0):
        """True se p está dentro do obstáculo aumentado de `margem` em cada lado."""
        x, y = p
        return (obs["x"] - margem <= x <= obs["x"] + obs["largura"] + margem and
                obs["y"] - margem <= y <= obs["y"] + obs["altura"] + margem)

    def dentro_obstaculo(self, p):
        """True se o ponto p (sem considerar o robô) está dentro de um obstáculo."""
        return any(self._dentro(o, p) for o in self.obstaculos)

    def ponto_livre(self, p, ignorar_obstaculos=False):
        """
        True se o robô 2x2 centrado em p cabe no mapa e não encosta em nenhum
        obstáculo.
        """
        x, y = p
        m = self.margem
        if not (m <= x <= self.largura - m and m <= y <= self.altura - m):
            return False
        if ignorar_obstaculos:
            return True
        return not any(self._dentro(o, p, m) for o in self.obstaculos)

    def segmento_livre(self, a, b, passo=0.5):
        """
        Verificação de colisão simplificada: amostra pontos P(α) = A + α(B - A),
        0 ≤ α ≤ 1, e testa se o robô 2x2 centrado em algum deles colide.
        """
        dist = math.dist(a, b)
        n = max(2, int(dist / passo) + 1)
        for i in range(n + 1):
            alfa = i / n
            p = (a[0] + alfa * (b[0] - a[0]), a[1] + alfa * (b[1] - a[1]))
            if not self.ponto_livre(p):
                return False
        return True

    # ------------------------------------------------------------------
    # Validação do mapa (representação auxiliar em grade)
    # ------------------------------------------------------------------
    def existe_caminho_grade(self):
        """
        BFS em uma grade de passo 1 (4-vizinhança) entre S e G, movendo o
        centro do robô 2x2 (ponto_livre já considera o tamanho do robô).
        """
        sx, sy = map(int, map(round, self.inicio))
        gx, gy = map(int, map(round, self.objetivo))
        visitado = set([(sx, sy)])
        fila = deque([(sx, sy)])
        while fila:
            x, y = fila.popleft()
            if (x, y) == (gx, gy):
                return True
            for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                nx, ny = x + dx, y + dy
                if (nx, ny) not in visitado and self.ponto_livre((nx, ny)):
                    visitado.add((nx, ny))
                    fila.append((nx, ny))
        return False
