class libro:
    def __init__(self, titulo, autor, anio,):
        self.titulo = titulo
        self.autor = autor
        self.anio = anio
        self._disponible = True

    def prestar(self):
        if self._disponible:
            self._disponible = False
            return True
        return False

    def devolver(self):
        self._disponible = True

    def mostrar_info(self):
        estado = "Disponible" if self._disponible else "Prestado"
        return f"'{self.titulo}' de {self.autor} ({self.anio}) - Estado: {estado}"

class biblioteca:
    def __init__(self):
        self.libros = []

    def agregar_libro(self, libro):
        self.libros.append(libro)

    def buscar_por_titulo(self, titulo):
        for libro in self.libros:
            if libro.titulo == titulo:
                return libro
        return None

    def listar_disponibles(self, libro):
        disponibles = []
        for libro in self.libros:
            if libro._disponible == True:
                disponibles.append(libro)
        return disponibles
                
    def prestar_por_titulo(self, titulo):
        for libro in self.libros:
            if libro.titulo == titulo:
                if libro._disponible == True:
                    libro._disponible == False
                    return True
                else:
                    return False
        return None 
        

