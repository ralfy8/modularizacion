from models import Libro
from typing import List


def obtener_libros_prueba() -> List[Libro]:
    """
    Devuelve una lista de libros de ejemplo para cargar en la biblioteca.
    """
    return [
        Libro("El Quijote", "Cervantes", 15.00, 3),
        Libro("Cien años", "García Márquez", 12.50, 2),
        Libro("1984", "Orwell", 10.00, 1)
    ]