from biblioteca_1 import Biblioteca
from datos_pruebas import obtener_libros_prueba


def main() -> None:
    """Crea la biblioteca, carga libros de prueba y muestra el menú."""
    inventario = Biblioteca("Biblioteca Central")

    # Cargar datos de prueba
    for libro in obtener_libros_prueba():
        inventario.agregar_libro(libro)

    # Menú simple
    while True:
        print("""
=== MENÚ ===
1. Prestar
2. Devolver
3. Comprar
4. Vender
5. Catálogo
0. Salir
""")
        op = input("Opción: ").strip()

        if op == "0":
            print("👋 ¡Hasta luego!")
            break
        elif op == "1":
            inventario.prestar_libro(input("Título: "))
        elif op == "2":
            inventario.devolver_libro(input("Título: "))
        elif op == "3":
            inventario.comprar_libro(
                input("Título: "),
                input("Autor: "),
                input("Precio: "),
                input("Cantidad: ")
            )
        elif op == "4":
            inventario.vender_libro(input("Título: "))
        elif op == "5":
            inventario.mostrar_catalogo()
        else:
            print("Opción inválida.")


if __name__ == "__main__":
    main()