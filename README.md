# Sistema de Gestión de Restaurante (restaurante_app)

Este proyecto es un sistema básico de gestión de un restaurante desarrollado en Python, aplicando los conceptos de **Programación Orientada a Objetos (POO)** y **Modularización**. El sistema permite registrar productos en el menú, dar de alta a clientes asignándoles una mesa y visualizar el estado actual del establecimiento a través de la consola.

## Información del Estudiante
* **Nombre Completo:** [Karen Antonela Chango Luna]
* **Carrera:** Tecnologías de la Información
* **Modalidad:** Virtual

---

## Estructura del Proyecto

El software se encuentra organizado de forma modular, separando las responsabilidades de la siguiente manera:

```text
restaurante_app/
├── modelos/
│   ├── producto.py    # Define la entidad Producto (nombre y precio)
│   └── cliente.py     # Define la entidad Cliente (nombre y número de mesa)
├── servicios/
│   └── restaurante.py # Clase controladora que administra las listas y la lógica
└── main.py            # Punto de arranque, crea objetos y ejecuta el sistema