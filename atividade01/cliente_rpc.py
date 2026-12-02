import xmlrpc.client

ENDERECO = "127.0.0.1"
PORTA= "8000"

cliente = xmlrpc.client.ServerProxy(f"http://{ENDERECO}:{PORTA}")


while True:

    print("--- Realizando operações matemáticas elementares com RPC")
    print("1 - Somar")
    print("2 - Multiplicar")
    print("3 - Subtrair")
    print("4 - Dividir")
    print("0 - Sair")

    opcao = input("Escolha uma opção: ")

    if opcao == "0":
        print("Encerrando cliente...")
        break

    if opcao in ("1", "2", "3", "4"):

        try:
            a = float(input("Digite o primeiro número: "))
            b = float(input("Digite o segundo número: "))

            if opcao == "1":
                resultado = cliente.somar(a, b)
            elif opcao == "2":
                resultado = cliente.multiplicar(a, b)
            elif opcao == "3":
                resultado = cliente.subtrair(a, b)
            else:
                resultado = cliente.dividir(a, b)

            print(f"Resultado: {resultado}")
            
        except ValueError as erro:
            print("Erro: Digite 'a' e 'b' como números válidos.")
            print(erro)
        except Exception as erro:
            print("Erro ao comunicar com o servidor:")
            print(erro)

    else:
        print("Opção inválida.")
