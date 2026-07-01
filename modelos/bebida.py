from .producto import Producto

class Bebida(Producto):
    """Clase hija: representa una bebida"""
    def __init__(self, nombre: str, precio: float, volumen_ml: int, tipo: str, disponible: bool = True) -> None:
        super().__init__(nombre, precio, disponible)
        # Atributos exclusivos de bebida
        self._volumen_ml = volumen_ml
        self._tipo = tipo.strip()

    # Sobreescritura para demostrar POLIMORFISMO
    def mostrar_informacion(self) -> None:
        print(f"🥤 Bebida: {self._nombre}")
        print(f"   Precio: ${self.obtener_precio():.2f} | Volumen: {self._volumen_ml} ml")
        print(f"   Tipo: {self._tipo} | Disponible: {'Sí' if self.esta_disponible() else 'No'}")