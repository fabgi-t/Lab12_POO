class producto:
    def __init__(self, nombre, precio > 0):
        self.nombre = nombre
        self.precio = precio

    def mostrar_info(self):
        return f"producto: {self.nombre} precio: {self.precio}"