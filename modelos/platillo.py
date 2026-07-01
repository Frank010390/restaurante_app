from .producto import Producto

class Platillo(Producto):
    """Clase hija: representa un platillo de comida"""
    def __init__(self, nombre: str, precio: float, calorias: int, tiempo_preparacion: int, disponible: bool = True) -> None:
        super().__init__(nombre, precio, disponible)
        self._calorias = calorias
        self._tiempo_preparacion = tiempo_preparacion

    def mostrar_informacion(self) -> None:
        print(f"🍽️  Platillo: {self._nombre}")
        print(f"   Precio: ${self.obtener_precio():.2f} | Calorías: {self._calorias} kcal")
        print(f"   Tiempo: {self._tiempo_preparacion} min | Disponible: {'Sí' if self.esta_disponible() else 'No'}")