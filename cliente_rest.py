from urllib.error import HTTPError
from urllib.request import urlopen
from urllib.parse import urlencode
import json

ENDERECO = "127.0.0.1"
PORTA= "8000"


while True:

    print("--- Realizando operações matemáticas elementares com REST")
    print("1 - Somar")
    print("2 - Multiplicar")
    print("3 - Subtrair")
    print("4 - Dividir")
    print("0 - Sair")

    opcao = input("Escolha uma opção: ")

    if opcao == "0":
        break

    if opcao in ("1","2","3","4"):

        try:
            a = float(input("Digite o primeiro número: "))
            b = float(input("Digite o segundo número: "))

            if opcao == "1":
                operacao = "somar"
            elif opcao == "2":
                operacao = "multiplicar"
            elif opcao == "3":
                operacao = "subtrair"
            else:
                operacao = "dividir"

            '''
            Transforma o dicionário 'chave: valor' em um parâmetro.
            Por exemplo, ({"a": 10.0, "b": 5.0}) em "a=10.0&b=5.0"
            '''
            parametros = urlencode({"a": a, "b": b})
            '''
            Armazena o endereço da URL que será lido e processado pelo servidor.
            '''            
            url = f"http://{ENDERECO}:{PORTA}/{operacao}?{parametros}"

            with urlopen(url) as resposta:
                #Descompacta o arquivo em bytes para string e depois o transforma em dicionário Python para ser exibido no terminal
                texto = resposta.read().decode("utf-8")
                dicionario = json.loads(texto)
                print(f"Resultado: {dicionario['resultado']}")

        except ValueError:
            print("Erro: Digite apenas números válidos.")
        except HTTPError as erro:
            # Captura erros 400/404 enviados pelo seu servidor (ex: divisão por zero)
            conteudo_erro = erro.read().decode("utf-8")
            dados_erro = json.loads(conteudo_erro)
            print(f"Erro do servidor ({erro.code}): {dados_erro['erro']}")
        except Exception as erro:
                    print("Erro ao comunicar com o servidor:")
                    print(erro)
    else:
        print("Opção inválida.")
