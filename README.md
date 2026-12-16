# Semana 4 – Gestión de un restaurante en Python

**Estudiante:** Edison Vinicio Murillo Ruales

## Descripción

El programa registra dos productos y dos clientes de El Rincón Amazónico. Al ejecutarlo, muestra en consola el nombre, la categoría y el precio de cada producto, junto con los nombres de los clientes y sus mesas.

## Estructura del proyecto

- `restaurante_app/modelos/producto.py` define la clase Producto y el formato del precio.
- `restaurante_app/modelos/cliente.py` define la clase Cliente y guarda la mesa asignada.
- `restaurante_app/servicios/restaurante.py` administra las listas de productos y clientes.
- `restaurante_app/main.py` importa las clases, crea los objetos y solicita el resumen.

## Ejecución

Desde la carpeta que contiene este README, ejecuta `python restaurante_app/main.py` con Python 3.6 o posterior.

## Reflexión

Al separar el programa en archivos entendí mejor dónde hacer cada cambio. Por ejemplo, si quiero mostrar el precio con dos decimales, puedo hacerlo en el método `__str__()` de Producto. Así puedo modificar la presentación sin tocar el registro de clientes ni el archivo principal.
