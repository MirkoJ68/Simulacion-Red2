import time

class Nodo:
    def __init__(self, nombre):
        self.nombre = nombre
        self.conexiones = []

    def agregar_conexion(self, nodo):
        self.conexiones.append(nodo)

    def eliminar_conexion(self, nodo):
        if nodo in self.conexiones:
            self.conexiones.remove(nodo)

    def enviar_mensaje(self, mensaje):
        print(f"{self.nombre} envía: {mensaje}")
        for nodo in self.conexiones:
            nodo.recibir_mensaje(mensaje)

    def recibir_mensaje(self, mensaje):
        print(f"{self.nombre} recibe: {mensaje}")


servidor = Nodo("Servidor")
cliente1 = Nodo("Cliente1")
cliente2 = Nodo("Cliente2")
cliente3 = Nodo("Cliente3")

servidor.agregar_conexion(cliente1)
servidor.agregar_conexion(cliente2)
servidor.agregar_conexion(cliente3)

print("Cliente 2 Conectando")
servidor.enviar_mensaje("Hola a todos")

time.sleep(2)
print("\nSimulando desconexion y reconexion dinámica")

servidor.eliminar_conexion(cliente2)

time.sleep(2)
servidor.agregar_conexion(cliente2)

time.sleep(2)
print("\nCliente 2 Reconectado")
servidor.enviar_mensaje("¡Hola de nuevo a todos!")