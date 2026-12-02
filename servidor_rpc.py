from xmlrpc.server import SimpleXMLRPCServer

ENDERECO = "127.0.0.1"
PORTA= 8000


#implementar funcoes RPC



servidor = SimpleXMLRPCServer( (ENDERECO, PORTA) )

#implementar registros das funcoes

print("Servidor RPC iniciado.")
print("Aguardando requisições...")

servidor.serve_forever()
