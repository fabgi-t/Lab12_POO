# Bitácora del laboratorio

1. ¿Qué breakpoint colocaste y qué valores de `cantidad` y `_stock` observaste?
2. ¿Cuál era la condición defectuosa de `inventario_con_error.py`? ¿Por qué permitía un stock negativo?
3. ¿Cómo comprobaste que tu corrección funciona, incluido el caso límite de vender exactamente el stock?
4. Describe una prueba pytest que falló, qué significó y cómo la resolviste.
5. ¿Qué hace `from producto import Producto` y desde qué carpeta ejecutaste el programa?

resp
1. puse el breakpoint en la linea del if dentro de vender. al correr en modo debug vi que cantidad valia 5 y _stock valia 3.

2. la condicion no revisaba bien que la cantidad fuera menor o igual al stock, entonces dejaba pasar ventas de mas. como vendia 5 de un stock de 3, la resta daba -2 y el stock quedaba negativo.

3. volvi a correr el debug con el mismo breakpoint. con vender(5) devuelve false y el stock sigue en 3. con vender(3) (justo el stock) devuelve true y queda en 0, sin pasarse a negativo.

4. me fallo una prueba de listar_disponibles con un typeerror porque la funcion pedia un parametro de mas (libro) y la llamaba sin nada. quite ese parametro y la prueba paso.

5. importa la clase producto del archivo producto.py para poder usarla en pedido.py. ejecute el programa desde la carpeta donde estan todos los archivos (main.py, pedido.py, producto.py); si no, python no encuentra el modulo.



