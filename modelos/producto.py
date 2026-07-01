class Producto:
    """Clase base para todos los productos"""
    def __init__(self, nombre: str, precio: float, disponible: bool = True):
        self._nombre = nombre.strip()
        self._precio = precio
        self._disponible = disponible

        if self._precio <= 0:
            raise ValueError("El precio debe ser mayor a 0")

    def obtener_precio(self) -> float:
        return self._precio

    def cambiar_precio(self, nuevo_precio: float) -> None:
        if nuevo_precio > 0:
            self._precio = nuevo_precio
        else:
            raise ValueError("El precio no puede ser cero ni negativo")

    def obtener_nombre(self) -> str:
        return self._nombre

    def esta_disponible(self) -> bool:
        return self._disponible

    def cambiar_disponibilidad(self, estado: bool) -> None:
        self._disponible = estado

    def mostrar_informacion(self) -> None:
        print(f"📦 Producto: {self._nombre} | Precio: ${self._precio:.2f} | Disponible: {'Sí' if self._disponible else 'No'}")