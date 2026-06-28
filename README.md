Sistema de Gestión de Restaurante

Autor:
Carlos Alberto Plúas Briones

Sistema desarrollado en Python utilizando Programación Orientada a Objetos. Permite registrar productos y clientes de un restaurante mediante clases, objetos y módulos separados. Almacena información detallada y utiliza tipos de datos adecuados para garantizar un funcionamiento correcto y ordenado.

El proyecto se organiza en la carpeta principal `restaurante_app`, que contiene dos subcarpetas: `modelos`, donde se definen las estructuras de los datos, y `servicios`, donde se gestiona la información. También se incluye el archivo principal `main.py` y los archivos `__init__.py` en cada carpeta para que Python los reconozca como módulos.

# Descripción de Archivos
En `modelos/producto.py` se encuentra la clase `Producto`, encargada de almacenar información como nombre, categoría, precio y estado de disponibilidad de cada plato o bebida. En `modelos/cliente.py` está la clase `Cliente`, utilizada para registrar los datos de cada persona, como su nombre, teléfono, correo electrónico y cantidad de visitas realizadas. El archivo `servicios/restaurante.py` contiene la clase `Restaurante`, encargada de administrar las listas donde se guardan los productos y clientes, además de incluir métodos para agregar y mostrar la información. Finalmente, `main.py` es el archivo principal donde se crean los objetos, se agregan al sistema y se muestra todo el contenido registrado en pantalla.

# Tipos de Datos Utilizados
Se emplean los tipos de datos correspondientes según la información: `str` para textos como nombres, categorías, teléfonos y correos; `float` para los precios de los productos; `int` para contar las visitas de los clientes; `bool` para indicar si un producto está disponible o no; y `list` como tipo compuesto para almacenar conjuntos de objetos de productos y clientes.

# Reflexión
La modularización nos permite organizar el código en diferentes archivos, facilitando así su mantenimiento, comprensión y reutilización. Separar responsabilidades permite crear programas más ordenados, flexibles y fáciles de modificar y entender, además de evitar errores y hacer que el código sea más claro para cualquier persona que lo revise.