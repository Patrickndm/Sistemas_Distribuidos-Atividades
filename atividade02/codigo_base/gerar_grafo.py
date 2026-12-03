import sys

import matplotlib.pyplot as plt

#inicializacao:
# python gerar_grafico.py nome_da_entrada.txt
# precisa dos tres logs da MESMA entrada, na mesma pasta do script:
# log_rand.txt; log_rr.txt; log_lc.txt
# exemplo: python gerar_grafico.py entrada01
# gera o arquivo comparacao_algoritmos_entrada01.png

#cada algoritmo com o seu titulo no grafico e o seu arquivo de log
ALGORITMOS = [
    ("Randômico", "log_rand.txt"),
    ("Round-Robin", "log_rr.txt"),
    ("Least Connections", "log_lc.txt"),
]


def ler_log(caminho):
    #uma lista de requisicoes ativas para cada servidor
    #o indice da lista representa a linha do log (um envio ou uma finalizacao)
    ativos_a = []
    ativos_b = []
    ativos_c = []

    with open(caminho, "r", encoding="utf-8") as arq:
        for linha in arq:
            linha = linha.strip()

            #ignora linhas vazias
            if not linha:
                continue

            #cada linha do log tem o formato A;B;C
            #converte cada parte para inteiro e guarda na lista do seu servidor
            a, b, c = linha.split(";")
            ativos_a.append(int(a))
            ativos_b.append(int(b))
            ativos_c.append(int(c))

    return ativos_a, ativos_b, ativos_c


if __name__ == '__main__':

    #se informado, o sufixo e acrescentado ao nome da imagem (ex.: entrada01)
    nome_imagem = "comparacao_algoritmos"
    if len(sys.argv) > 1:
        nome_imagem += f"_{sys.argv[1]}"
    nome_imagem += ".png"

    #uma figura com tres graficos lado a lado, um para cada algoritmo
    fig, eixos = plt.subplots(1, 3, figsize=(15, 5))

    #percorre os tres graficos e os tres algoritmos em paralelo
    for eixo, (titulo, caminho) in zip(eixos, ALGORITMOS):
        ativos_a, ativos_b, ativos_c = ler_log(caminho)

        #desenha uma linha para cada servidor
        eixo.plot(ativos_a, label="Servidor A")
        eixo.plot(ativos_b, label="Servidor B")
        eixo.plot(ativos_c, label="Servidor C")

        eixo.set_title(titulo)
        eixo.set_xlabel("Requisição")
        eixo.set_ylabel("Requisições ativas")
        eixo.grid(True)
        eixo.legend()

        #pico de requisicoes ativas de cada servidor, para comparar os algoritmos no terminal
        print(f"{titulo}: pico A={max(ativos_a)} B={max(ativos_b)} C={max(ativos_c)}")

    #ajusta o espacamento entre os graficos e salva em png
    plt.tight_layout()
    plt.savefig(nome_imagem)

    print(f"Gráfico salvo em {nome_imagem}")