from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante

def main():
    mi_restaurante = Restaurante("Restaurante el sabor de casa")

    plato1 = Producto("Arroz con menestra y carne asada", 8.00, "Plato Principal", True)
    plato2 = Producto("Caldo de gallina criolla", 7.50, "Plato Principal", True)
    bebida1 = Producto("Jugo de Mora", 1.25, "Bebida", True)

    cliente1 = Cliente("Kimberly Ortega", "0950124392", "Kimtega51@gmail.com")
    cliente2 = Cliente("Karina Mendoza", "0995858457", "Karindoza12@gmail.com")
    cliente2.registrar_visita()  

    mi_restaurante.agregar_producto(plato1)
    mi_restaurante.agregar_producto(plato2)
    mi_restaurante.agregar_producto(bebida1)
    mi_restaurante.agregar_cliente(cliente1)
    mi_restaurante.agregar_cliente(cliente2)
    mi_restaurante.mostrar_productos()
    mi_restaurante.mostrar_clientes()

if __name__ == "__main__":
    main()