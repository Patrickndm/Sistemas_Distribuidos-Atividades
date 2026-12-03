import socket
import sys
import time

#inicializacao:
# python servidor.py [porta] [rotulo]
# Para ficar condizente com o balanceador, utilizar as combinações:
# 8001 A
# 8002 B
# 8003 C

host = "127.0.0.1"

porta = int(sys.argv[1])
rotulo = sys.argv[2]
tam_buffer_udp = 1500

sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
sock.bind((host, porta))

print(f"[Servidor {rotulo}] ouvindo em {host}:{porta}")

while True:
    #exemplo de mensagem recebida: REQUEST;1;10
    dados, endereco = sock.recvfrom(tam_buffer_udp)
    mensagem = dados.decode().strip()
    
    #divide cada parte da mensagem pelo separador ";"
    #se a mensagem não tiver 3 partes ou a primeira parte não for "REQUEST", ignora a mensagem  
    partes = mensagem.split(";")
    if len(partes) != 3 or partes[0] != "REQUEST":
        continue

    #armazena as partes da mensagem em variáveis diferentes, ignorando a primeira parte que é apenas o tipo da mensagem
    #simula o tempo de processamento da requisição
    #envia para o balanceador a mensagem de finalização da requisição
    _, id_requisicao, tempo = partes
    time.sleep(int(tempo) / 1000)
    sock.sendto(f"DONE;{id_requisicao};{rotulo}".encode(), endereco)
    
    print(f"[Servidor {rotulo}] finalizou {id_requisicao}") 

sock.close()
