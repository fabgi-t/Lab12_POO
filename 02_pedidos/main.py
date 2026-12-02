from producto import Producto
from pedido import Pedido

prod1 = Producto("Camisa", 25)
prod2 = Producto("Pantalon", 40)

mi_pedido = Pedido("Juan")
mi_pedido.agregar_producto(prod1)
mi_pedido.agregar_producto(prod2)

print("Total del pedido:", mi_pedido.calcular_total())
print("")
print(mi_pedido.mostrar_resumen())
