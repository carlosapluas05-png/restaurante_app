from modelos.producto import Producto
from modelos.cliente import Cliente

class Restaurante:
    def __init__(self, nombre_restaurante: str):
        self.nombre_restaurante: str = nombre_restaurante
      
        self.lista_productos: list[Producto] = []
        self.lista_clientes: list[Cliente] = []

    def agregar_producto(self, producto: Producto) -> None:
        self.lista_productos.append(producto)

    def agregar_cliente(self, cliente: Cliente) -> None:
        self.lista_clientes.append(cliente)

    def mostrar_productos(self) -> None:
        print(f"\n== MENÚ DE {self.nombre_restaurante.upper()} ==")
        if not self.lista_productos:
            print("No hay productos registrados todavía.")
            return
        for producto in self.lista_productos:
            print(producto)

    def mostrar_clientes(self) -> None:
        print(f"\n== REGISTRO DE CLIENTES ==")
        if not self.lista_clientes:
            print("No hay clientes registrados todavía.")
            return
        for cliente in self.lista_clientes:
            print(cliente)