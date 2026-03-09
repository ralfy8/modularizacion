from models import Libro
from typing import Optional


class Biblioteca:
    """Clase que representa una biblioteca con catálogo de libros."""

    def __init__(self, nombre: str):
        """
        Inicializa la biblioteca con nombre, catálogo vacío e ingresos en 0.
        """
        self.nombre: str = nombre
        self.catalogo: list[Libro] = []
        self.ingresos: float = 0.0

    # ── VALIDACIONES INTERNAS ──────────────────────────────

    def _validar_titulo(self, titulo: str) -> tuple[bool, str]:
        """Valida que el título tenga al menos 2 caracteres."""
        titulo = titulo.strip()
        if len(titulo) < 2:
            return False, "El título debe tener al menos 2 caracteres."
        return True, titulo

    def _validar_autor(self, autor: str) -> tuple[bool, str]:
        """Valida que el autor tenga al menos 2 caracteres."""
        autor = autor.strip()
        if len(autor) < 2:
            return False, "El autor debe tener al menos 2 caracteres."
        return True, autor

    def _validar_precio(self, valor: str) -> tuple[bool, float]:
        """Valida que el precio sea un número positivo."""
        try:
            precio = float(valor)
            if precio <= 0:
                raise ValueError
            return True, precio
        except ValueError:
            return False, "El precio debe ser un número positivo."

    def _validar_cantidad(self, valor: str) -> tuple[bool, int]:
        """Valida que la cantidad sea un entero positivo."""
        try:
            cantidad = int(valor)
            if cantidad <= 0:
                raise ValueError
            return True, cantidad
        except ValueError:
            return False, "La cantidad debe ser un número entero positivo."

    # ── LÓGICA ──────────────────────────────────────────────

    def agregar_libro(self, libro: Libro) -> None:
        """Agrega un libro al catálogo."""
        self.catalogo.append(libro)
        print(f"✅ '{libro.titulo}' añadido al catálogo.")

    def buscar_libro(self, titulo: str) -> Optional[Libro]:
        """Busca un libro por título, ignorando mayúsculas/minúsculas."""
        for libro in self.catalogo:
            if libro.titulo.lower() == titulo.lower():
                return libro
        return None

    def prestar_libro(self, titulo: str) -> None:
        """Marca un libro como prestado si está disponible."""
        ok, titulo = self._validar_titulo(titulo)
        if not ok:
            print(f"❌ {titulo}")
            return

        libro = self.buscar_libro(titulo)
        if not libro:
            print("❌ Libro no encontrado.")
        elif libro.prestado:
            print("⚠️  El libro ya está prestado.")
        else:
            libro.prestado = True
            print(f"📖 Libro '{titulo}' prestado con éxito.")

    def devolver_libro(self, titulo: str) -> None:
        """Marca un libro como devuelto si estaba prestado."""
        ok, titulo = self._validar_titulo(titulo)
        if not ok:
            print(f"❌ {titulo}")
            return

        libro = self.buscar_libro(titulo)
        if not libro:
            print("❌ Libro no encontrado.")
        elif not libro.prestado:
            print("⚠️  El libro no estaba prestado.")
        else:
            libro.prestado = False
            print(f"🔄 Libro '{titulo}' devuelto. ¡Gracias!")

    def comprar_libro(self, titulo: str, autor: str, precio_str: str, cantidad_str: str) -> None:
        """
        Compra un libro: si existe aumenta stock, si no lo agrega al catálogo.
        """
        ok, titulo = self._validar_titulo(titulo)
        if not ok:
            print(f"❌ {titulo}")
            return

        ok, autor = self._validar_autor(autor)
        if not ok:
            print(f"❌ {autor}")
            return

        ok, precio = self._validar_precio(precio_str)
        if not ok:
            print(f"❌ {precio}")
            return

        ok, cantidad = self._validar_cantidad(cantidad_str)
        if not ok:
            print(f"❌ {cantidad}")
            return

        existente = self.buscar_libro(titulo)
        if existente:
            existente.cantidad += cantidad
            print(f"📦 Stock de '{titulo}' actualizado a {existente.cantidad} unidades.")
        else:
            nuevo = Libro(titulo, autor, precio, cantidad)
            self.agregar_libro(nuevo)

    def vender_libro(self, titulo: str) -> None:
        """Vende un libro si hay stock y no está prestado."""
        ok, titulo = self._validar_titulo(titulo)
        if not ok:
            print(f"❌ {titulo}")
            return

        libro = self.buscar_libro(titulo)
        if not libro:
            print("❌ Libro no encontrado.")
        elif libro.cantidad <= 0:
            print("⚠️  Sin stock disponible.")
        elif libro.prestado:
            print("⚠️  El libro está prestado, no se puede vender.")
        else:
            libro.cantidad -= 1
            self.ingresos += libro.precio
            print(f"💰 Vendido '{libro.titulo}' por ${libro.precio:.2f}. Ingresos totales: ${self.ingresos:.2f}")

    def mostrar_catalogo(self) -> None:
        """Muestra todos los libros del catálogo."""
        print(f"\n📚 Catálogo de '{self.nombre}':")
        if not self.catalogo:
            print("   (vacío)")
        for libro in self.catalogo:
            print(f"   {libro}")