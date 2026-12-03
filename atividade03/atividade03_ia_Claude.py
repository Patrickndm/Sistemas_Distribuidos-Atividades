"""
Atividade Prática 03 - Simulação de replicação dinâmica iniciada pelo servidor.

Arquivo gerado por IA (Claude, da Anthropic) a partir da especificação da
atividade, sem usar a implementação do aluno, para fins de comparação.

Uso:
    python atividade03_ia.py [arquivo_de_entrada] [semente_opcional]

Exemplo:
    python atividade03_ia.py entrada.txt 42
"""

import random
import statistics
import sys
from dataclasses import dataclass

import matplotlib.pyplot as plt


@dataclass
class Servidor:
    rotulo: str
    rtt_primario_min: float   # RTT servidor -> primário (ms)
    rtt_primario_max: float
    max_usuarios: int
    rtt_usuario_min: float    # RTT usuário -> servidor (ms)
    rtt_usuario_max: float
    limiar_pct: float         # % de usuários a partir da qual se cria réplica

    @property
    def limiar_usuarios(self):
        # ex.: 80% de 250 usuários = 200 usuários
        return self.max_usuarios * self.limiar_pct / 100

    def tem_replica(self, usuarios_ativos):
        # o primário cria a réplica "a partir do" limiar e a destrói quando a
        # carga volta a ficar abaixo dele
        return usuarios_ativos >= self.limiar_usuarios

    def sortear_rtt(self, com_replica):
        # com réplica: só o salto usuário -> servidor
        rtt = random.uniform(self.rtt_usuario_min, self.rtt_usuario_max)

        # sem réplica: o servidor ainda precisa buscar o dado no primário
        if not com_replica:
            rtt += random.uniform(self.rtt_primario_min, self.rtt_primario_max)

        return rtt


def ler_entrada(caminho):
    with open(caminho, "r", encoding="utf-8") as arq:
        # ignora linhas em branco
        linhas = [l.strip() for l in arq if l.strip()]

    n = int(linhas[0])

    servidores = []
    for linha in linhas[1:1 + n]:
        p = linha.split()
        servidores.append(
            Servidor(
                rotulo=p[0],
                rtt_primario_min=float(p[1]),
                rtt_primario_max=float(p[2]),
                max_usuarios=int(p[3]),
                rtt_usuario_min=float(p[4]),
                rtt_usuario_max=float(p[5]),
                limiar_pct=float(p[6]),
            )
        )

    t = int(linhas[1 + n])

    cargas = []
    for linha in linhas[2 + n:2 + 2 * n]:
        valores = [int(v) for v in linha.split()]
        if len(valores) != t:
            raise ValueError(f"Esperados {t} valores de carga, encontrados {len(valores)}")
        cargas.append(valores)

    return servidores, t, cargas


def simular(servidores, t, cargas):
    # séries temporais: média de RTT por servidor a cada instante
    # (None quando não há nenhuma solicitação, pois a média não existe)
    series = {s.rotulo: [] for s in servidores}
    replicas = {s.rotulo: [] for s in servidores}

    for instante in range(t):
        for servidor, carga in zip(servidores, cargas):
            usuarios = carga[instante]
            com_replica = servidor.tem_replica(usuarios)

            if usuarios == 0:
                media = None
            else:
                rtts = [servidor.sortear_rtt(com_replica) for _ in range(usuarios)]
                media = statistics.mean(rtts)

            series[servidor.rotulo].append(media)
            replicas[servidor.rotulo].append(com_replica)

    return series, replicas


def plotar(series, t, arquivo_saida):
    fig, eixo = plt.subplots(figsize=(10, 5))

    for rotulo, medias in series.items():
        # None vira lacuna na linha (instantes sem solicitações)
        eixo.plot(range(t), medias, marker="o", label=f"Servidor {rotulo}")

    eixo.set_title("Média de RTT por servidor ao longo da simulação")
    eixo.set_xlabel("Unidade de tempo")
    eixo.set_ylabel("RTT médio (ms)")
    eixo.set_xticks(range(t))
    eixo.grid(True)
    eixo.legend()

    plt.tight_layout()
    plt.savefig(arquivo_saida, dpi=120)


def resumir(series, replicas):
    for rotulo, medias in series.items():
        validas = [m for m in medias if m is not None]
        ativos = [i for i, r in enumerate(replicas[rotulo]) if r]
        print(
            f"Servidor {rotulo}: RTT médio geral = {statistics.mean(validas):.2f} ms | "
            f"instantes com réplica ativa = {ativos}"
        )


def main():
    caminho = sys.argv[1] if len(sys.argv) > 1 else "entrada.txt"
    if len(sys.argv) > 2:
        random.seed(int(sys.argv[2]))

    servidores, t, cargas = ler_entrada(caminho)
    series, replicas = simular(servidores, t, cargas)

    resumir(series, replicas)
    plotar(series, t, "rtt_servidores_ia.png")
    print("Gráfico salvo em rtt_servidores_ia.png")


if __name__ == "__main__":
    main()
