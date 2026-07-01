# =============================================================================
# ARCHIVO: main.py
# FUNCIÓN: Muestra el menú principal y conecta las distintas funciones
# del programa (registrar, ver, actualizar, eliminar productos, etc.)
# =============================================================================

# --- Importaciones ---
import os

from colorama import Fore, Style, init

init(autoreset=True)

from database import crear_tabla

from crud import (
    registrar_producto,
    ver_productos,
    actualizar_producto,
    eliminar_producto,
    buscar_por_id,
    reporte_stock_bajo
)

# --- Funciones ---
def limpiar_pantalla():
    """Limpia la consola bajo sistemas Windows."""
    os.system('cls' if os.name == 'nt' else 'clear')

def desea_repetir(accion):
    """Pregunta al operador si desea repetir la última acción ejecutada."""
    while True:
        sub_respuesta = input(f"\n¿Desea {accion} otro producto? (s/n): ").strip().lower()
        if sub_respuesta == 's':
            return True
        elif sub_respuesta == 'n':
            return False
        else:
            print(Fore.RED + Style.BRIGHT + "⚠️ Error: Opción no válida. Ingrese únicamente 's' para Sí o 'n' para No.")

def mostrar_menu():
    """Dibuja el menú de opciones."""
    bloque_sombra = "▒"
    sombra_color = Fore.BLACK + Style.BRIGHT + bloque_sombra + Style.RESET_ALL

    print("\n ╔═════════════════════════════════════════╗")
    print(" ║    SISTEMA DE GESTIÓN DE INVENTARIO     ║" + sombra_color)
    print(" ╠═════════════════════════════════════════╣" + sombra_color)
    print(" ║  1 — Registrar nuevo producto           ║" + sombra_color)
    print(" ║  2 — Ver todos los productos            ║" + sombra_color)
    print(" ║  3 — Actualizar producto por ID         ║" + sombra_color)
    print(" ║  4 — Eliminar producto por ID           ║" + sombra_color)
    print(" ║  5 — Buscar producto por ID             ║" + sombra_color)
    print(" ║  6 — Reporte de stock bajo              ║" + sombra_color)
    print(" ║                                         ║" + sombra_color)
    print(" ║  0 — Salir del programa                 ║" + sombra_color)
    print(" ╚═════════════════════════════════════════╝" + sombra_color)
    print("  " + Fore.BLACK + Style.BRIGHT + (bloque_sombra * 42) + Style.RESET_ALL)
    print()

def main():
    """Punto de entrada e inicio de la sesión del sistema de inventario."""
    crear_tabla()
    mensaje_error = ""
    
    while True:
        limpiar_pantalla()
        mostrar_menu()
        
        if mensaje_error:
            print(mensaje_error)
            mensaje_error = ""
            
        opcion = input("Seleccione una opción: ").strip()
        
        if opcion == "1":
            limpiar_pantalla()
            while True:
                registrar_producto()
                if not desea_repetir("agregar"): break
            input("\nPresione ENTER para regresar al menú principal...")
        elif opcion == "2":
            limpiar_pantalla()
            ver_productos()
            input("\nPresione ENTER para regresar al menú principal...")
        elif opcion == "3":
            limpiar_pantalla()
            while True:
                actualizar_producto()
                if not desea_repetir("actualizar"): break
            input("\nPresione ENTER para regresar al menú principal...")
        elif opcion == "4":
            limpiar_pantalla()
            while True:
                eliminar_producto()
                if not desea_repetir("eliminar"): break
            input("\nPresione ENTER para regresar al menú principal...")
        elif opcion == "5":
            limpiar_pantalla()
            while True:
                buscar_por_id()
                if not desea_repetir("buscar"): break
            input("\nPresione ENTER para regresar al menú principal...")
        elif opcion == "6":
            limpiar_pantalla()
            while True:
                reporte_stock_bajo()
                if not desea_repetir("consultar"): break
            input("\nPresione ENTER para regresar al menú principal...")
        elif opcion == "0":
            limpiar_pantalla()
            print("\n" + Fore.MAGENTA + "👋 ¡Finalizando la sesión del sistema de inventario!\n")
            break
        else:
            mensaje_error = Fore.RED + Style.BRIGHT + "🔢 Error: Opción no válida. Elija un número disponible en el menú.\n"

if __name__ == "__main__":
    main()
