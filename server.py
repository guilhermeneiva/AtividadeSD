# Importa o servidor XML-RPC que permite chamadas remotas
from xmlrpc.server import SimpleXMLRPCServer
import random

numeroSecreto = 0
limiteInferior = 1
limiteSuperior = 100

def iniciarJogo():
     global numeroSecreto 
     numeroSecreto = random.randint(limiteInferior, limiteSuperior)
     print(f'O numero secreto e {numeroSecreto}')
     return f'Adivinhe um numero entre {limiteInferior} e {limiteSuperior}'
    

def adivinharNumero(palpite):
    if not isinstance(palpite, int):
        return "Erro: O palpite deve ser um número inteiro."
    
    print(f'Palpite do cliente foi: {palpite}')
    
    if palpite < numeroSecreto:
        return 'é maior, tente novamente'
    elif palpite > numeroSecreto:
       return 'é menor, tente novamente'
    else:
        iniciarJogo()
        return 'voce acertou, novo numero gerado'    
    
    
# Cria o servidor na porta 8000 (localhost)
server = SimpleXMLRPCServer(("localhost", 8080))

server.register_function(iniciarJogo, "iniciarJogo")
server.register_function(adivinharNumero, "adivinharNumero")

# Exibe mensagem informando que o servidor está ativo
print("Servidor RPC em execução...")

# Mantém o servidor escutando indefinidamente
server.serve_forever()