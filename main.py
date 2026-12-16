from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante


def main():
    local = Restaurante("El Rincón Amazónico")
    plato = Producto("Maito de tilapia", "Plato fuerte", 7.50)
    bebida = Producto("Jugo de naranjilla", "Bebida", 1.25)
    cliente1 = Cliente("Ana", 2)
    cliente2 = Cliente("Luis", 5)

    local.agregar_producto(plato)
    local.agregar_producto(bebida)
    local.registrar_cliente(cliente1)
    local.registrar_cliente(cliente2)
    local.mostrar_registros()


if __name__ == "__main__":
    main()
