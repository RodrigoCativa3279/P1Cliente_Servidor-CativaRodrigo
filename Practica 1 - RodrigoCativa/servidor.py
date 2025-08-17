import os
import socket
import threading
from datetime import datetime

TARIFA_BASE = 150
tarifas = {
    "SantaFe": {"recargo": 200, "dias": 2},
    "Cordoba": {"recargo": 250, "dias": 3},
    "LaPampa": {"recargo": 180, "dias": 2},
    "EntreRios": {"recargo": 220, "dias": 1}
}

def atender_cliente(conexion, direccion):
    print(f"Cliente conectado desde {direccion}")
    while True:
        try:
            mensaje = conexion.recv(1024).decode()
            if not mensaje:
                break

            if mensaje.lower() == "salir":
                print(f"Cliente {direccion} desconectado")
                break

            try:
                destino, peso_str = mensaje.split(";")
                destino = destino.strip()
                peso = float(peso_str.strip())
            except:
                conexion.send("formato invalido. Use Ciudad;Peso".encode())
                continue

            if destino not in tarifas:
                respuesta = "Ciudad no registrada, intente con otro destino"
            else:
                recargo = tarifas[destino]["recargo"]
                dias = tarifas[destino]["dias"]
                costo_total = peso * TARIFA_BASE + recargo
                ahora = datetime.now().strftime("%d/%m/%Y %H:%M:%S")

                respuesta = (
                    f"Ciudad destino: {destino}\n"
                    f"Costo total: ${costo_total}\n"
                    f"Tiempo estimado de entrega: {dias} días\n"
                    f"Fecha y hora del cálculo: {ahora}"
                )

            conexion.send(respuesta.encode())

        except Exception as e:
            print(f"Error con cliente {direccion}: {e}")
            break

    conexion.close()

def iniciar_servidor():
    servidor = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    servidor.bind(("localhost", 12345))
    servidor.listen(5) 
    print("Servidor esperando conexion (Escribir en otra terminal python simulacion.py )")

    while True:
        conexion, direccion = servidor.accept()
        hilo = threading.Thread(target=atender_cliente, args=(conexion, direccion))
        hilo.start()

if __name__ == "__main__":
    iniciar_servidor()
