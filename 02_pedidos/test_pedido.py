"""Implementación individual: consulta Instrucciones.md y escribe todo el código desde cero."""
import unittest
from producto import Producto
from pedido import Pedido


class TestPedido(unittest.TestCase):
    def test_total_dos_productos(self):
        pedido = Pedido("Pedro")
        p1 = Producto("Libro", 15)
        p2 = Producto("Lapiz", 5)
        pedido.agregar_producto(p1)
        pedido.agregar_producto(p2)

        self.assertEqual(pedido.calcular_total(), 20)

    def test_pedido_vacio(self):
        pedido = Pedido("Maria")
        self.assertEqual(pedido.calcular_total(), 0)

    def test_tipo_incorrecto(self):
        pedido = Pedido("Luis")
        with self.assertRaises(TypeError):
            pedido.agregar_producto("esto no es un producto")

    def test_precio_invalido(self):
        with self.assertRaises(ValueError):
            Producto("Error", -10)


if __name__ == "__main__":
    unittest.main()