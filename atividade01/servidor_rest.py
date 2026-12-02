from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import urlparse, parse_qs
import json

ENDERECO = "127.0.0.1"
PORTA= 8000


class ServidorREST(BaseHTTPRequestHandler):

    def do_GET(self):
        
        url = urlparse(self.path)
        parametros = parse_qs(url.query)

        try:
            a = float(parametros.get("a", [0])[0])
            b = float(parametros.get("b", [0])[0])

            if url.path == "/somar":
                resultado = a + b
            elif url.path == "/multiplicar":
                resultado = a * b
            elif url.path == "/subtrair":
                resultado = a - b
            elif url.path == "/dividir":
                if b != 0:
                    resultado = a / b
                else:
                    self.enviar_resposta(400, "Erro: Divisão por zero não é permitida.")
                    return
            else:
                self.enviar_resposta(404, "Operação não encontrada")
                return

            resposta = {"resultado": resultado}
            self.enviar_resposta(200, resposta)
        except ValueError as erro:
            self.enviar_resposta(400, f"Erro ao processar a requisição: {erro}")
            return     


    def enviar_resposta(self, codigo, resposta):
        self.send_response(codigo)
        self.send_header("Content-type", "application/json; charset=utf-8")
        self.end_headers()
        self.wfile.write(json.dumps(resposta).encode("utf-8"))


#codigo principal
servidor = HTTPServer((ENDERECO, PORTA), ServidorREST)

print("Servidor REST iniciado, aguardando requisições...")

servidor.serve_forever()
