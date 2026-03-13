from enum import Enum

class RolEmpleado(Enum):
    BARISTA = 1
    MESERO = 2
    GERENTE = 3

class Temperatura(Enum):
    FRIA = 1
    CALIENTE = 2

class EstadoPedido(Enum):
    PENDIENTE = 1
    PREPARANDO = 2
    ENTREGADO = 3

class Persona:
    # Clase base
    def __init__(self, idPersona, nombre, email):
        self.idPersona = idPersona
        self.nombre = nombre
        self.email = email

    def login(self):
        print("El usuario " + self.nombre + " ha iniciado sesion.")

    def actualizarPerfil(self):
        print("El perfil de " + self.nombre + " ha sido actualizado.")

class Cliente(Persona):
    def __init__(self, idPersona, nombre, email):
        super().__init__(idPersona, nombre, email)
        self.puntosFidelidad = 0
        self.historialPedidos = []

    def realizarPedido(self, pedido):
        self.historialPedidos.append(pedido)
        self.puntosFidelidad = self.puntosFidelidad + 10
        print("El cliente " + self.nombre + " ha realizado un nuevo pedido.")

    def consultarHistorial(self):
        print("Historial de pedidos de " + self.nombre + ":")
        for p in self.historialPedidos:
            print("- Pedido ID:", p.idPedido)

    def canjearPuntos(self):
        print("El cliente " + self.nombre + " ha canjeado sus puntos.")
        self.puntosFidelidad = 0

class Empleado(Persona):
    def __init__(self, idPersona, nombre, email, idEmpleado, rol):
        super().__init__(idPersona, nombre, email)
        self.idEmpleado = idEmpleado
        self.rol = rol

    def actualizarInventario(self, inventario, ingrediente, cantidad):
        inventario.ingredientes[ingrediente] = cantidad
        print("El empleado " + self.nombre + " actualizo el inventario.")

    def cambiarEstadoPedido(self, pedido, nuevoEstado):
        pedido.estado = nuevoEstado
        print("El pedido " + str(pedido.idPedido) + " ahora esta en estado: " + nuevoEstado.name)

class ProductoBase:
    def __init__(self, idProducto, nombre, precioBase):
        self.idProducto = idProducto
        self.nombre = nombre
        self.precioBase = precioBase

class Bebida(ProductoBase):
    def __init__(self, idProducto, nombre, precioBase, tamaño, temperatura):
        super().__init__(idProducto, nombre, precioBase)
        self.tamaño = tamaño
        self.temperatura = temperatura
        self.modificadores = []

    def agregarExtra(self, extra, precioExtra):
        self.modificadores.append(extra)
        self.precioBase = self.precioBase + precioExtra
        print("Se agrego " + extra + " a la bebida " + self.nombre)

    def calcularPrecioFinal(self):
        return self.precioBase

class Postre(ProductoBase):
    def __init__(self, idProducto, nombre, precioBase, esVegano, sinGluten):
        super().__init__(idProducto, nombre, precioBase)
        self.esVegano = esVegano
        self.sinGluten = sinGluten

class Pedido:
    def __init__(self, idPedido):
        self.idPedido = idPedido
        self.productos = []
        self.estado = EstadoPedido.PENDIENTE
        self.total = 0.0

    def calcularTotal(self):
        suma = 0
        for producto in self.productos:
            suma = suma + producto.precioBase
        self.total = suma
        return self.total

    def validarStock(self, inventario):
        print("Validando stock para el pedido " + str(self.idPedido) + "...")
        return True # Se asume que hay stock para no complicar el codigo de primer semestre

class Inventario:
    def __init__(self):
        self.ingredientes = {}

    def reducirStock(self, ingrediente, cantidad):
        if ingrediente in self.ingredientes:
            self.ingredientes[ingrediente] = self.ingredientes[ingrediente] - cantidad
            print("Stock de " + ingrediente + " reducido.")
            if self.ingredientes[ingrediente] <= 0:
                self.notificarFaltante(ingrediente)

    def notificarFaltante(self, ingrediente):
        print("ALERTA: Ya no hay " + ingrediente + " en el inventario.")