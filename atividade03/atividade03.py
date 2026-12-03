import sys
import random
import statistics
import matplotlib.pyplot as plt

class ServidorLocal:
    def __init__(self, line):
        
        parts = line.split()

        self.isReplicaAtiva = False

        # Atribuição e conversão de cada campo
        self.label: str = parts[0]
        self.rtt_primary_min: float = float(parts[1])
        self.rtt_primary_max: float = float(parts[2])
        self.max_users: int = int(parts[3])
        self.rtt_user_min: float = float(parts[4])
        self.rtt_user_max: float = float(parts[5])
        self.replication_threshold_pct: float = float(parts[6])

    def __repr__(self) -> str:
        return (
            f"Servidor(label='{self.label}', "
            f"rtt_primario=[{self.rtt_primary_min}, {self.rtt_primary_max}] ms, "
            f"max_usuarios={self.max_users}, "
            f"rtt_usuario=[{self.rtt_user_min}, {self.rtt_user_max}] ms, "
            f"limiar_replica={self.replication_threshold_pct}%)"
        )
    
    def verificaReplicaDinamica(self, usuariosAtivos):
        if usuariosAtivos >= self.max_users * (self.replication_threshold_pct / 100):
            self.isReplicaAtiva = True
        else:
            self.isReplicaAtiva = False

    def simulaRTT(self):
        rtt_usuario_servidor = random.uniform(self.rtt_user_min, self.rtt_user_max)
        
        if not self.isReplicaAtiva:
            rtt_servidor_servprimario = random.uniform(self.rtt_primary_min, self.rtt_primary_max)
            return rtt_usuario_servidor + rtt_servidor_servprimario
        
        return rtt_usuario_servidor

def carregarComponentes(caminhoArq):
    with open(caminhoArq, 'r') as f:
        linhas = f.readlines()
        n = int(linhas.pop(0).strip())
        servidores = []

        for i in range(n):
            linhaArqEntrada = linhas.pop(0).strip()
            servidores.append(ServidorLocal(linhaArqEntrada))
            # print(servidores[i])
        t = int(linhas.pop(0).strip())
        
        cargasTrabalho = []
        for i in range(n):
            cargaLinha = linhas.pop(0).strip().split()
            cargasTrabalho.append([int(val) for val in cargaLinha])
            
        return servidores, t, cargasTrabalho


def simular(servidores, t, cargasTrabalho):

    logs_rtts = {s.label: [] for s in servidores}

    for tempoSim in range(t):
        for indice_servidor in range(len(servidores)):
            usuarios_ativos = cargasTrabalho[indice_servidor][tempoSim]

            servidores[indice_servidor].verificaReplicaDinamica(usuarios_ativos)

            rtts = []
            
            for usuario in range(usuarios_ativos):
                rtts.append(servidores[indice_servidor].simulaRTT())

            media_rtts = 0 if usuarios_ativos == 0 else statistics.mean(rtts)
            logs_rtts[servidores[indice_servidor].label].append(media_rtts)


    return logs_rtts

def plotar_grafico(resultados, t):
    #geramos uma figura com um unico grafico
    fig, eixo = plt.subplots(figsize=(10, 5))

    #cria uma linha por servidor, com o rtt medio dos usuarios em cada instante
    for label, rtts in resultados.items():
        eixo.plot(range(t), rtts, label=f"Servidor {label}")

    eixo.set_title("RTT médio dos usuários ao longo do tempo")
    eixo.set_xlabel("Tempo")
    eixo.set_ylabel("RTT médio (ms)")
    eixo.grid(True)
    eixo.legend()

    #faz o ajuste do espacamento e salva em png
    plt.tight_layout()
    plt.savefig("rtt_servidores.png")


if __name__ == "__main__":    
    arqEntrada = sys.argv[1]
    servidores, t, cargasTrabalho = carregarComponentes(arqEntrada)
    logs = simular(servidores, t, cargasTrabalho)
    print(logs)
    plotar_grafico(logs, t)