from modelos import platillo
from modelos.platillo import Platillo
from modelos.bebida import Bebida
from servicios import restaurante
from servicios.restaurante import Restaurante

def main():
    
    mi_restaurante = Restaurante("Sabor Ecuatoriano")

    try:
        
        platillo1 = Platillo("Encebollado", 8.50, 450, 25)
        platillo2 = Platillo("Llapingachos con huevo", 6.75, 380, 20)
        bebida1 = Bebida("Agua de horchata", 2.25, 500, "Refresco natural")
        bebida2 = Bebida("Café negro", 1.80, 240, "Caliente")
    
        bebida2.cambiar_precio(1.60)

        mi_restaurante.agregar_producto(platillo1)
        mi_restaurante.agregar_producto(platillo2)
        mi_restaurante.agregar_producto(bebida1)
        mi_restaurante.agregar_producto(bebida2)

        mi_restaurante.mostrar_catalogo_completo()

    except ValueError as error:
        print(f"⚠️ Error en el sistema: {error}")

if __name__ == "__main__":
    main()