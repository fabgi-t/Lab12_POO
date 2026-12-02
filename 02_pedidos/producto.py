class Producto:
    def __init__(self, nombre, precio):
        if precio <= 0:
            raise ValueError("El precio debe ser mayor a 0")
        self.nombre = nombre
        self.precio = precio

    def mostrar_info(self):
        return f"producto: {self.nombre} precio: {self.precio}"