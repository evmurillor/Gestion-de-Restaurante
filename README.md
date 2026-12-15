Sistema de Gestión de Restaurante

## Datos del estudiante

- Nombre completo: Edison Vinicio Murillo Ruales
- Universidad: Universidad Estatal Amazónica
- Carrera: Tecnologías de la Información
- Asignatura: Programación Orientada a Objetos
- Semana: 4
- Lenguaje de programación: Python

## Descripción del proyecto

En esta actividad desarrollé un sistema básico de gestión
de un restaurante llamado El Rincón Amazónico, utilizando
los fundamentos de la Programación Orientada a Objetos.

El programa permite registrar productos y clientes, almacenar
su información y mostrar los datos de manera organizada
en la consola.

Para su desarrollo utilicé clases, objetos, atributos,
constructores, métodos e importaciones entre archivos.

## Objetivo

Aplicar los conocimientos adquiridos sobre la organización
modular de un proyecto en Python, separando las responsabilidades
de cada clase para facilitar la comprensión y el mantenimiento
del código.

## Estructura del proyecto

### Carpeta restaurante_app

Es la carpeta principal que contiene los módulos necesarios
para el funcionamiento del programa.

### Carpeta modelos

Contiene las clases que representan los elementos del restaurante.

- producto.py: contiene la clase Producto, que almacena el
  nombre, la categoría y el precio de cada producto.

- cliente.py: contiene la clase Cliente, que almacena el
  nombre del cliente y el número de mesa asignada.

### Carpeta servicios

- restaurante.py: contiene la clase Restaurante, encargada
  de administrar los productos y clientes registrados,
  mediante métodos que permiten agregar y mostrar información.

### Archivo principal

- main.py: es el punto de inicio del programa. Se encarga
  de importar las clases, crear los objetos y ejecutar los
  métodos correspondientes.

## Conceptos aplicados

- Programación Orientada a Objetos.
- Clases y objetos.
- Atributos y métodos.
- Constructor __init__().
- Método especial __str__().
- Abstracción.
- Importación de módulos.
- Separación de responsabilidades.

## Ejecución del programa

Para ejecutar el programa se debe abrir el proyecto en
Visual Studio Code y ejecutar el archivo main.py.

También se puede ejecutar desde la terminal utilizando
el siguiente comando desde la raíz del repositorio:

python restaurante_app/main.py

## Reflexión personal

Al desarrollar esta actividad pude comprender la importancia
de organizar un programa en diferentes archivos, ya que
esto me permitió identificar con mayor facilidad la función
que cumple cada clase dentro del sistema.

Por ejemplo, si necesito modificar la información de un
producto, puedo hacerlo directamente en el archivo producto.py
sin tener que revisar todo el programa.

También aprendí cómo utilizar las importaciones para que
los diferentes archivos puedan trabajar en conjunto.
Considero que modularizar el código es importante porque
facilita la identificación de errores, permite realizar
cambios de manera ordenada y ayuda a comprender mejor
el funcionamiento del programa.
