#BaseHTTPRequestHandler: classe base que sabe lidar com requisições HTTP. Você a herda e define o que fazer em cada tipo de requisição.
#HTTPServer: o servidor em si, que escuta numa porta e entrega cada requisição ao handler.
#urlparse e parse_qs: separam a URL em partes (caminho, parâmetros) para você ler o que o cliente pediu.
#json: converte dicionários Python em texto JSON (e vice-versa), o formato padrão de respostas REST.

from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import urlparse, parse_qs
import json

# Endereço IP do localhost: a própria máquina acessa o servidor.
ENDERECO = "127.0.0.1"
#Porta de acesso. Acessada em http://127.0.0.1:8000
PORTA= 8000


class ServidorREST(BaseHTTPRequestHandler):

    def do_GET(self):
        ''' 
        urlparse() retorna um objeto estruturado (uma tupla nomeada) contendo todas as partes separadas da URL.
        Se for aplicado, por exemplo, na URL: /somar?a=10.0&b=5.0 HTTP/1.1", retorna:
            ParseResult(
                scheme='',
                netloc='',
                path='/somar',
                params='',
                query='a=10.0&b=5.0',
                fragment='',
            ) 
        '''
        url = urlparse(self.path)
        ''' 
        parse_qs(), ou parse query string, transforma a string dos parâmetros da URL (chamada de string query) em um dicionário Python
        Se for aplicado, por exemplo, em
            ParseResult(
                scheme='',
                netloc='',
                path='/somar',
                params='',
                query='a=10.0&b=5.0',
                fragment='',
            ) 
        Retornará o dicionário:
            {"a": ["10.0"], "b": ["5.0"]}
        '''
        parametros = parse_qs(url.query)

        '''
        Verifica se a rota da URL e os parâmetros estão corretos.
        '''
        if url.path not in ("/somar", "/multiplicar", "/subtrair", "/dividir"):
           self.enviar_resposta(404, "Erro 404: Rota não encontrada") 
           return
        elif "a" not in parametros or "b" not in parametros:
            self.enviar_resposta(400, "Erro 400: Parâmetros 'a' e 'b' são obtrigatórios") 
            return
        else:
            '''
            Tenta transformar o valor das chaves "a" e "b" em flutuantes.
            Se não funcionar, retorna mensagem de erro
            '''
            try:
                a = float(parametros["a"][0])
                b = float(parametros["b"][0])
            except ValueError:
                self.enviar_resposta(400, "Erro 400: Parâmetors 'a' e 'b' precisam ser números")
                return
        
        if url.path == "/somar":
            resultado = a + b
        elif url.path == "/multiplicar":
            resultado = a * b
        elif url.path == "/subtrair":
            resultado = a - b
        else:
            resultado = a / b
        
        self.enviar_resposta(200, {"resultado": resultado})

    # Recebe a resposta do GET, com base no HTTP enviado pelo usuário e estrutura o retorno dessa resposta
    def enviar_resposta(self, codigo, dados):
        # Define o status HTTP (200, 400, 404, etc.)
        self.send_response(codigo)

        # Avisa ao navegador/cliente que a resposta é JSON com acentuação UTF-8
        self.send_header("Content-Type", "application/json; charset=utf-8")

        # Encerra os cabeçalhos
        self.end_headers()

        # Converte o dicionário Python para texto JSON (ensure_ascii=False mantém acentos legíveis)
        corpo_json = json.dumps(dados, ensure_ascii=False)

        # Converte o texto para bytes e envia pela rede
        self.wfile.write(corpo_json.encode("utf-8"))


#codigo principal
#Cria o servidor, ligando endereço e porta à sua classe, e serve_forever() o mantém rodando em loop esperando requisições. Pare com Ctrl+C.
servidor = HTTPServer((ENDERECO, PORTA), ServidorREST)

print("Servidor REST iniciado, aguardando requisições...")

servidor.serve_forever()
