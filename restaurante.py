class Restaurante:
    def __init__(self, nombre):
        self.nombre = nombre
        self.productos = []
        self.clientes = []

    def agregar_producto(self, producto):
        self.productos.append(producto)

    def registrar_cliente(self, cliente):
        self.clientes.append(cliente)

    def mostrar_registros(self):
        print(self.nombre)
        print("\nProductos")
        for producto in self.productos:
            print(producto)

        print("\nClientes")
        for cliente in self.clientes:
            print(cliente)
