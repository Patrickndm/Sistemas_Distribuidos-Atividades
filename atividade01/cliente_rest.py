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
        print("Encerrando cliente...")
        break

    if opcao == "1" or opcao == "2" or opcao == "3" or opcao == "4":

        try:
            a = float(input("Digite o primeiro número: "))
            b = float(input("Digite o segundo número: "))

            if opcao == "1":
                operacao = "somar"
            elif opcao == "2":
                operacao = "multiplicar"
            elif opcao == "3":
                operacao = "subtrair"
            elif opcao == "4":
                operacao = "dividir"

            parametros = urlencode({"a": a, "b": b})
            url = f"http://{ENDERECO}:{PORTA}/{operacao}?{parametros}"

            with urlopen(url) as resposta:
                resultado = json.loads(resposta.read().decode())
                print(f"Resultado: {resultado['resultado']}")

        except ValueError as erro:
            print("Erro: Digite 'a' e 'b' como números válidos.")
        except Exception as erro:
            print("Erro ao comunicar com o servidor:")
            print(erro)

    else:
        print("Opção inválida.")
