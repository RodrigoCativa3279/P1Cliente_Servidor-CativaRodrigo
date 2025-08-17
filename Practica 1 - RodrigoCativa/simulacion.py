import socket
import threading
import time

def cliente_simulado(nombreSucursal, pedidos):
    cliente = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    cliente.connect(("localhost", 12345))
    print(f"{nombreSucursal} conectado al servidor")

    for pedido in pedidos:
        print(f"{nombreSucursal} enviando: {pedido}")
        cliente.send(pedido.encode())
        respuesta = cliente.recv(1024).decode()
        print(f"{nombreSucursal} Respuesta:\n{respuesta}\n")
        time.sleep(1)

    cliente.send("salir".encode())
    cliente.close()
    print(f"{nombreSucursal} desconectado")

def simulacion():
    pedidosSucursal1 = ["SantaFe;5", "Cordoba;3"]
    pedidosSucursal2 = ["LaPampa;2", "Mendoza;3"]  # HILO ENVIA SOLICITUD DE CIUDAD NO REGISTRADA (es para mostrar el mensaje de error)
    pedidosSucursal3 = ["Cordoba;1", "SantaFe;7"]

    hilos = [
        threading.Thread(target=cliente_simulado, args=("SUCURSAL1", pedidosSucursal1)),
        threading.Thread(target=cliente_simulado, args=("SUCURSAL2", pedidosSucursal2)),
        threading.Thread(target=cliente_simulado, args=("SUCURSAL3", pedidosSucursal3)),
    ]

    for h in hilos:
        h.start()

    for h in hilos:
        h.join()

if __name__ == "__main__":
    simulacion()
