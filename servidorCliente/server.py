import socket
import math

HOST = "127.0.0.1"
PORT = 5000


def process_message(message):
    """
    Esta função recebe a mensagem enviada pelo cliente
    e deve retornar a resposta que será enviada de volta.
    """

    # implementar comportamento do servidor aqui

    return "NOT_IMPLEMENTED"


def start_server():

    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:

        s.bind((HOST, PORT))
        s.listen()

        print("Servidor escutando em", HOST, PORT)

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