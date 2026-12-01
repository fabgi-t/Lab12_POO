"""Implementación individual: consulta Instrucciones.md y escribe todo el código desde cero."""
from producto import Producto

class pedido:
    def __init__(self, cliente, lista):
        self.cliente = cliente
        self._lista