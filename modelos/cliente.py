class Cliente:
    def __init__(self, nombre, numero_de_mesa):
        self.nombre = nombre
        self.numero_de_mesa = numero_de_mesa

    def __str__(self):
        return f"Cliente: {self.nombre} - Número de Mesa: {self.numero_de_mesa}"