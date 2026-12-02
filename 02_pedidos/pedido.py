"""Implementación individual: consulta Instrucciones.md y escribe todo el código desde cero."""
from producto import Producto


class Pedido:
    def __init__(self, cliente):
        self.cliente = cliente
        self._productos = []

    def agregar_producto(self, producto):
        if not isinstance(producto, Producto):
            raise TypeError("debe ser producto")
        self._productos.append(producto)

    def calcular_total(self):
        total = 0
        for item in self._productos:
            total = total + item.precio
        return total

    def mostrar_resumen(self):
        resumen = f"cliente: {self.cliente}\n"
        for item in self._productos:
            resumen = resumen + item.mostrar_info() + "\n"
        resumen = resumen + f"total: {self.calcular_total()}"
        return resumen