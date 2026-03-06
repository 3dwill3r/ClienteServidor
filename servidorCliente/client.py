import socket

HOST = "127.0.0.1"
PORT = 5000


def build_message():
    """
    Esta função deve gerar a solicitação que será enviada ao servidor.
    """

    # completar implementação

    operacao = input("Selecione uma operação: ")
    entrada = input("Informe a entrada: ")

    return f"{operacao}:{entrada}"


def start_client():

    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:

        s.connect((HOST, PORT))

        message = build_message()

        print("Enviando:", message)

        s.sendall((message + "\n").encode())

        data = s.recv(1024)

        print("Resposta do servidor:", data.decode().strip())


if __name__ == "__main__":
    start_client()