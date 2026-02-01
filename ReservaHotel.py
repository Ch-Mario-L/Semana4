# Clase Cliente
class Cliente:
    def __init__(self, nombre, cedula):
        # Atributos del cliente
        self.nombre = nombre
        self.cedula = cedula

    def mostrar_cliente(self):
        print("Cliente:", self.nombre)
        print("Cédula:", self.cedula)


# Clase Reserva
class Reserva:
    def __init__(self, cliente, dias):
        # Atributos de la reserva
        self.cliente = cliente
        self.dias = dias

    def mostrar_reserva(self):
        print("Reserva realizada por:")
        self.cliente.mostrar_cliente()
        print("Días de estadía:", self.dias)


# Crear objetos
cliente1 = Cliente("Mario Chango", "0102030405")
reserva1 = Reserva(cliente1, 3)

# Mostrar información
reserva1.mostrar_reserva()
