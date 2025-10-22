# Importa o cliente XML-RPC
import xmlrpc.client

# Cria o proxy de comunicação com o servidor RPC
proxy = xmlrpc.client.ServerProxy("http://localhost:8080/")


resultado = proxy.iniciarJogo()
print('----------------------------------------------')
print(f'Servidor {resultado}')
print('----------------------------------------------')

while True:
        # Pede o palpite ao usuário
        palpite_str = input("Seu palpite (ou 'sair' para encerrar): ")

        if palpite_str.lower() == 'sair':
            print("Fim de jogo. Desconectando...")
            break

        palpite = int(palpite_str)

        resultado = proxy.adivinharNumero(palpite)

        print(f"-> Resposta do Servidor: {resultado}")

        if "VOCÊ ACERTOU" in resultado:
            print("-" * 40)
            print("Preparando para a próxima rodada...")
            print("-" * 40)

# Exibe o resultado retornado pelo servidor
#print("Resultado da soma remota:", resultado)