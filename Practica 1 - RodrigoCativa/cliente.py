import os
import socket

cliente = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
cliente.connect(("localhost", 12345))
print("Conectado al servidor RápidoExpress.")

while True:
    mensaje = input("Ingrese destino;peso (o 'salir' para terminar): ")
    cliente.send(mensaje.encode())

    if mensaje.lower() == "salir":
        break

    respuesta = cliente.recv(1024).decode()
    print(f"Respuesta del servidor {respuesta}")
cliente.close()
os.system("pause")
