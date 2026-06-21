from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante

mi_restaurante = Restaurante("Restaurante La Buena Mesa")
print(f"Bienvenido a {mi_restaurante.nombre_restaurante}!")

plato1 = Producto("Pizza Familiar", 12.99)
plato2 = Producto("Hamburguesa con papas", 8.50)
bebida1 = Producto("Coca-Cola", 2.00)

mi_restaurante.agregar_producto(plato1)
mi_restaurante.agregar_producto(plato2)
mi_restaurante.agregar_producto(bebida1)

print("-" * 40)

cliente1 = Cliente("Juan Pérez", 5)
cliente2 = Cliente("María López", 3)

mi_restaurante.agregar_cliente(cliente1)
mi_restaurante.agregar_cliente(cliente2)

mi_restaurante.mostrar_estado()
