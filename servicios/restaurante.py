class Restaurante:
    def __init__(self, nombre_restaurante):
        self.nombre_restaurante = nombre_restaurante
        self.lista_productos = []
        self.lista_clientes = []
    def agregar_producto(self, producto):
        self.lista_productos.append(producto)
        print(f"✔ Producto '{producto.nombre}' agregado al menú.")
    def agregar_cliente(self, cliente):
        self.lista_clientes.append(cliente)
        print(f"✔ Cliente '{cliente.nombre}' registrado en la mesa {cliente.numero_de_mesa}.")
    def mostrar_estado(self):
        print("\n--- MENÚ DEL RESTAURANTE ---")
        for prod in self.lista_productos:
            print(prod)
        print("\n--- CLIENTES ACTUALES ---")
        for cli in self.lista_clientes:
            print(cli)        
