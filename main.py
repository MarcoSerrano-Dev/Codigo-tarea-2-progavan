from models import *

def main():
    print("--- SISTEMA DE LA CAFETERIA ---")

    # CLIENTES
    c1 = Cliente(1, "Juan Perez", "juan@gmail.com")
    c2 = Cliente(2, "Maria Garcia", "maria@gmail.com")
    c3 = Cliente(3, "Pedro Lopez", "pedro@gmail.com")
    c4 = Cliente(4, "Ana Martinez", "ana@gmail.com")
    c5 = Cliente(5, "Luis Rodriguez", "luis@gmail.com")
    c6 = Cliente(6, "Carmen Ruiz", "carmen@gmail.com")
    c7 = Cliente(7, "Jose Hernandez", "jose@gmail.com")
    c8 = Cliente(8, "Lucia Diaz", "lucia@gmail.com")
    c9 = Cliente(9, "Diego Torres", "diego@gmail.com")
    c10 = Cliente(10, "Elena Sanz", "elena@gmail.com")

    print("\nLista de Clientes Registrados:")
    print(c1.nombre)
    print(c2.nombre)
    print(c3.nombre)
    print(c4.nombre)
    print(c5.nombre)
    print(c6.nombre)
    print(c7.nombre)
    print(c8.nombre)
    print(c9.nombre)
    print(c10.nombre)

    # EMPLEADOS
    e1 = Empleado(101, "Carlos", "carlos@cafe.com", "E01", RolEmpleado.BARISTA)
    e2 = Empleado(102, "Sofia", "sofia@cafe.com", "E02", RolEmpleado.MESERO)
    e3 = Empleado(103, "Andres", "andres@cafe.com", "E03", RolEmpleado.GERENTE)
    e4 = Empleado(104, "Laura", "laura@cafe.com", "E04", RolEmpleado.BARISTA)
    e5 = Empleado(105, "Miguel", "miguel@cafe.com", "E05", RolEmpleado.MESERO)
    e6 = Empleado(106, "Rosa", "rosa@cafe.com", "E06", RolEmpleado.BARISTA)
    e7 = Empleado(107, "Javier", "javier@cafe.com", "E07", RolEmpleado.MESERO)
    e8 = Empleado(108, "Isabel", "isabel@cafe.com", "E08", RolEmpleado.BARISTA)
    e9 = Empleado(109, "Fernando", "fernando@cafe.com", "E09", RolEmpleado.MESERO)
    e10 = Empleado(110, "Marta", "marta@cafe.com", "E10", RolEmpleado.GERENTE)

    print("\n--- Empleados en turno ---")
    print("1. ", e1.nombre, "-", e1.rol.name)
    print("2. ", e2.nombre, "-", e2.rol.name)
    print("3. ", e3.nombre, "-", e3.rol.name)
    print("4. ", e4.nombre, "-", e4.rol.name)
    print("5. ", e5.nombre, "-", e5.rol.name)
    print("6. ", e6.nombre, "-", e6.rol.name)
    print("7. ", e7.nombre, "-", e7.rol.name)
    print("8. ", e8.nombre, "-", e8.rol.name)
    print("9. ", e9.nombre, "-", e9.rol.name)
    print("10.", e10.nombre, "-", e10.rol.name)

    # BEBIDAS
    b1 = Bebida(201, "Cafe Americano", 25.0, "Grande", Temperatura.CALIENTE)
    b2 = Bebida(202, "Frappe Fresa", 45.0, "Mediano", Temperatura.FRIA)
    b3 = Bebida(203, "Te Verde", 30.0, "Grande", Temperatura.CALIENTE)
    b4 = Bebida(204, "Chocolate", 35.0, "Chico", Temperatura.CALIENTE)
    b5 = Bebida(205, "Latte", 40.0, "Mediano", Temperatura.CALIENTE)
    b6 = Bebida(206, "Mocha", 42.0, "Grande", Temperatura.CALIENTE)
    b7 = Bebida(207, "Limonada", 28.0, "Mediano", Temperatura.FRIA)
    b8 = Bebida(208, "Espresso", 20.0, "Chico", Temperatura.CALIENTE)
    b9 = Bebida(209, "Capuchino", 38.0, "Grande", Temperatura.CALIENTE)
    b10 = Bebida(210, "Soda Italiana", 35.0, "Grande", Temperatura.FRIA)

    # POSTRES
    p1 = Postre(301, "Pay de Limon", 30.0, False, False)
    p2 = Postre(302, "Brownie", 25.0, False, False)
    p3 = Postre(303, "Galleta Avena", 15.0, True, True)
    p4 = Postre(304, "Cheesecake", 45.0, False, False)
    p5 = Postre(305, "Muffin", 20.0, False, False)
    p6 = Postre(306, "Donut", 18.0, False, False)
    p7 = Postre(307, "Pastel Chocolate", 50.0, False, False)
    p8 = Postre(308, "Gelatina", 12.0, False, True)
    p9 = Postre(309, "Alfajor", 22.0, False, False)
    p10 = Postre(310, "Pan de Muerto", 25.0, False, False)

    print("\nProductos listos en el menu.")

    # PEDIDOS
    ped1 = Pedido(1001)
    ped1.productos.append(b1)
    ped1.productos.append(p1)

    ped2 = Pedido(1002)
    ped2.productos.append(b2)
    
    ped3 = Pedido(1003)
    ped3.productos.append(b3)

    ped4 = Pedido(1004)
    ped4.productos.append(b4)

    ped5 = Pedido(1005)
    ped5.productos.append(b5)

    ped6 = Pedido(1006)
    ped6.productos.append(b6)

    ped7 = Pedido(1007)
    ped7.productos.append(b7)

    ped8 = Pedido(1008)
    ped8.productos.append(b8)

    ped9 = Pedido(1009)
    ped9.productos.append(b9)

    ped10 = Pedido(1010)
    ped10.productos.append(b10)

    # Calcular totales y mostrar
    print("\nTotales de los 10 pedidos:")
    print("Ped 1:", ped1.calcularTotal())
    print("Ped 2:", ped2.calcularTotal())
    print("Ped 3:", ped3.calcularTotal())
    print("Ped 4:", ped4.calcularTotal())
    print("Ped 5:", ped5.calcularTotal())
    print("Ped 6:", ped6.calcularTotal())
    print("Ped 7:", ped7.calcularTotal())
    print("Ped 8:", ped8.calcularTotal())
    print("Ped 9:", ped9.calcularTotal())
    print("Ped 10:", ped10.calcularTotal())

    # Pruebas de logica
    print("\n--- PRUEBAS DE METODOS ---")
    c1.login()
    c1.realizarPedido(ped1)
    e1.cambiarEstadoPedido(ped1, EstadoPedido.PREPARANDO)

if __name__ == "__main__":
    main()