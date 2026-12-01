from biblioteca import libro, biblioteca

def test_busqueda_inexistente():
    b = biblioteca()
    assert b.buscar_por_titulo("X") is None