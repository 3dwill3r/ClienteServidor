import socket
import math

HOST = "127.0.0.1"
PORT = 5000


def quadrado(entrada):
    numero = int(entrada)
    resultado = numero ** 2
    return str(resultado)

def raiz(entrada):
    numero = int(entrada)
    resultado = math.sqrt(numero)
    return str(resultado)

def maiuscula(entrada):
    resultado = entrada.upper()
    return resultado

def minuscula(entrada):
    resultado = entrada.lower()
    return resultado

def process_message(message):
    """
    Esta função recebe a mensagem enviada pelo cliente
    e deve retornar a resposta que será enviada de volta.
    """

    # implementar comportamento do servidor aqui


    operacao, entrada = message.split(":")

    if operacao == "1":
        return quadrado(entrada)

    elif operacao == "2":
        return raiz(entrada)

    elif operacao == "3":
        return maiuscula(entrada)

    elif operacao == "4":
        return minuscula(entrada)

    else:
        return "Operação inválida"



def start_server():

    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:

        s.bind((HOST, PORT))
        s.listen()

        print("Servidor escutando em", HOST, PORT)

        while(1):
            conn, addr = s.accept()

            with conn:

                print("Cliente conectado:", addr)

                while True:

                    data = conn.recv(1024)

                    if not data:
                        break

                    message = data.decode().strip()

                    print("Recebido:", message)

                    response = process_message(message)

                    conn.sendall((response + "\n").encode())


if __name__ == "__main__":
    start_server()