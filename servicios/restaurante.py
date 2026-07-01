from modelos.producto import Producto

class Restaurante:
    """Clase de servicio: administra el catálogo de productos"""
    def __init__(self, nombre_restaurante: str):
        self.nombre = nombre_restaurante
        # ✅ FALTABA ESTA LÍNEA: inicializar la lista vacía
        self._lista_productos: list[Producto] = []

    def agregar_producto(self, producto: Producto) -> None:
        """Agrega un producto válido al catálogo"""
        if isinstance(producto, Producto):
            self._lista_productos.append(producto)
            print(f"✅ Agregado exitosamente: {producto.obtener_nombre()}")
        else:
            print("❌ Error: El elemento no es un producto válido")

    def mostrar_catalogo_completo(self) -> None:
        """Muestra todo el catálogo (demuestra polimorfismo)"""
        print(f"\n===== CATÁLOGO: {self.nombre.upper()} =====")
        if not self._lista_productos:
            print("⚠️ El catálogo está vacío")
            return

        for indice, producto in enumerate(self._lista_productos, 1):
            print(f"\n--- Producto {indice} ---")
            producto.mostrar_informacion()