# =============================================================================
# ARCHIVO: crud.py
# FUNCIÓN: Contiene las funciones para registrar, ver, actualizar, eliminar
# y buscar productos en la base de datos.
# =============================================================================

# --- Importaciones ---
import sqlite3
from colorama import Fore, Style
from database import crear_conexion, registrar_error_log

# --- Funciones de gestión de productos ---
def registrar_producto():
    """Registra un producto validando de forma estricta cada campo de ingreso."""
    print("\n" + Fore.CYAN + Style.BRIGHT + "--- Registrar Nuevo Producto ---")
    while True:
        nombre = input("Nombre (Obligatorio): ").strip()
        if nombre:
            break # termina el while xq "nombre" se completó
        print(Fore.RED + "❌ Error: El nombre no puede estar vacío.")
        
    descripcion = input("Descripción (Opcional): ").strip() or None

    while True:
        try:
            cantidad_input = input("Cantidad en stock (Obligatorio): ").strip()
            if not cantidad_input:
                print(Fore.RED + "❌ Error: La cantidad es obligatoria.")
                continue # reinicia el while si no se completa el "cantidad_input"
            cantidad = int(cantidad_input)
            if cantidad < 0:
                print(Fore.RED + "❌ Error: La cantidad no puede ser negativa.")
                continue # reinicia el while si "cantidad_input" es negativo
            break # termina el while si "cantidad_input" es entero positivo
        except ValueError: # captura error lanzado por int() cuando se ingresa algo que no se puede convertir a número entero
            print(Fore.RED + "❌ Error: La cantidad debe ser un número entero.")

    while True:
        try:
            precio_input = input("Precio (Obligatorio): ").strip()
            if not precio_input:
                print(Fore.RED + "❌ Error: El precio es obligatorio.")
                continue # reinicia el while si "precio_input" es negativo
            precio = float(precio_input)
            if precio <= 0:
                print(Fore.RED + "❌ Error: El precio debe ser mayor a cero.")
                continue # reinicia el while si "precio_input" es negativo
            break # termina el while si "precio_input" es float positivo
        except ValueError: # captura error lanzado por float() cuando se ingresa algo que no se puede convertir a número float
            print(Fore.RED + "❌ Error: El precio debe ser un número válido.")

    categoria = input("Categoría (Opcional): ").strip()
    if categoria == "":
        categoria = None

    conexion = crear_conexion()
    if conexion:
        try:
            cursor = conexion.cursor()
            cursor.execute("""INSERT INTO productos (nombre, descripcion, cantidad, precio, categoria) 
                              VALUES (?, ?, ?, ?, ?);""", (nombre, descripcion, cantidad, precio, categoria))
            conexion.commit()
            print(Fore.GREEN + Style.BRIGHT + "✨ ¡Producto registrado con éxito!")
        except sqlite3.Error as e:
            conexion.rollback()
            print(Fore.RED + f"❌ Fallo en la inserción de datos: {e}. Operación revertida.")
            registrar_error_log("SQL_INSERT", "registrar_producto", str(e), {"nombre_intentado": nombre})
        finally:
            conexion.close()

def ver_productos():
    """Muestra la lista completa de artículos formateada en columnas con contador."""
    print("\n" + Fore.CYAN + Style.BRIGHT + "--- Lista de Productos ---")
    conexion = crear_conexion()
    if conexion:
        try:
            cursor = conexion.cursor()
            cursor.execute("SELECT * FROM productos;")
            productos = cursor.fetchall()
            
            if not productos:
                print(Fore.YELLOW + "📂 No hay productos en el inventario.")
            else:
                print(Fore.BLUE + Style.BRIGHT + f"{'ID':<5} | {'Nombre':<20} | {'Categoría':<15} | {'Stock':<8} | {'Precio':<10}")
                print(Fore.BLUE + "-" * 65)
                for p in productos:
                    cat = p[5] if p[5] else "Sin categoría"
                    print(f"{Fore.YELLOW}{p[0]:<5} {Fore.WHITE}| {p[1]:<20} | {cat:<15} | {p[3]:<8} | ${p[4]:<10.2f}")
                
                print(Fore.BLUE + "-" * 65)
                print(Fore.CYAN + Style.BRIGHT + f"📊 Total de productos en inventario: {len(productos)}")
        except sqlite3.Error as e:
            print(Fore.RED + f"❌ Error al leer los registros: {e}")
            registrar_error_log("SQL_SELECT_ALL", "ver_productos", str(e))
        finally:
            conexion.close()

def actualizar_producto():
    """Modifica los datos de un artículo controlando estrictamente las restricciones."""
    print("\n" + Fore.CYAN + Style.BRIGHT + "--- Actualizar Producto por ID ---")
    while True:
        try:
            id_prod_input = input("Ingrese el ID a modificar: ").strip()
            if not id_prod_input:
                print(Fore.RED + "🆔 Error: El ID es obligatorio.")
                continue
            id_prod = int(id_prod_input)
            break
        except ValueError:
            print(Fore.RED + "🆔 Error: ID inválido. Debe ser un número entero.")

    conexion = crear_conexion()
    if conexion:
        try:
            cursor = conexion.cursor()
            cursor.execute("SELECT * FROM productos WHERE id = ?;", (id_prod,))
            p = cursor.fetchone()
            if not p:
                print(Fore.RED + "🔍 Error: No se encontró el producto con ese ID.")
                return

            print(Fore.YELLOW + f"\nActual: ID {p[0]} - {p[1]}")
            print(Fore.WHITE + Style.DIM + "Presione ENTER para mantener el valor actual.")

            nuevo_nombre = input(f"Nuevo Nombre [{p[1]}]: ").strip()
            if not nuevo_nombre:
               nuevo_nombre = p[1]

            if p[2]:
                texto_actual = p[2]
            else:
                texto_actual = 'Vacío'
            desc_input = input(f"Nueva Descripción [{texto_actual}]: ").strip()
            if not desc_input:
                nuevo_desc = p[2]
            else:
                nuevo_desc = desc_input

            while True:
                nuevo_cant_input = input(f"Nueva Cantidad [{p[3]}]: ").strip()
                if nuevo_cant_input:
                    try:
                        nueva_cant = int(nuevo_cant_input)
                        if nueva_cant < 0:
                            print(Fore.RED + "❌ Error: Cantidad negativa. Intente nuevamente.")
                            continue
                        break
                    except ValueError:
                        print(Fore.RED + "❌ Error: Cantidad inválida. Debe ser un número entero.")
                        continue
                else:
                    nueva_cant = p[3]
                    break

            while True:
                nuevo_precio_input = input(f"Nuevo Precio [{p[4]}]: ").strip()
                if nuevo_precio_input:
                    try:
                        nuevo_precio = float(nuevo_precio_input)
                        if nuevo_precio <= 0:
                            print(Fore.RED + "❌ Error: El precio debe ser mayor a cero. Intente nuevamente.")
                            continue
                        break
                    except ValueError:
                        print(Fore.RED + "❌ Error: Precio inválido. Debe ser un número válido.")
                        continue
                else:
                    nuevo_precio = p[4]
                    break

            nueva_cat = input(f"Nueva Categoría [{p[5] or 'Vacío'}]: ").strip() or p[5]

            cursor.execute("""UPDATE productos SET nombre=?, descripcion=?, cantidad=?, precio=?, categoria=? 
                              WHERE id=?;""", (nuevo_nombre, nuevo_desc, nueva_cant, nuevo_precio, nueva_cat, id_prod))
            conexion.commit()
            print(Fore.GREEN + Style.BRIGHT + "✅ ¡Producto actualizado correctamente!")
        except sqlite3.Error as e:
            conexion.rollback()
            print(Fore.RED + f"❌ Fallo en la actualización: {e}. Cambios revertidos.")
            registrar_error_log("SQL_UPDATE", "actualizar_producto", str(e), {"id_producto_afectado": id_prod})
        finally:
            conexion.close()

def eliminar_producto():
    """Borra un producto del sistema previa confirmación obligatoria e insistente."""
    print("\n" + Fore.CYAN + Style.BRIGHT + "--- Eliminar Producto por ID ---")
    while True:
        try:
            id_prod_input = input("Ingrese el ID a eliminar: ").strip()
            if not id_prod_input:
                print(Fore.RED + "🆔 Error: El ID es obligatorio.")
                continue
            id_prod = int(id_prod_input)
            break
        except ValueError:
            print(Fore.RED + "🆔 Error: ID inválido. Debe ser un número entero.")

    conexion = crear_conexion()
    if conexion:
        try:
            cursor = conexion.cursor()
            cursor.execute("SELECT * FROM productos WHERE id = ?;", (id_prod,))
            p = cursor.fetchone()
            if not p:
                print(Fore.RED + "🔍 Error: No se encontró el producto.")
            else:
                while True:
                    confirmar = input(Fore.RED + Style.BRIGHT + f"⚠️ ¿Seguro que desea eliminar '{p[1]}'? (s/n): ").strip().lower()
                    if confirmar == 's':
                        cursor.execute("DELETE FROM productos WHERE id = ?;", (id_prod,))
                        conexion.commit()
                        print(Fore.GREEN + "🗑️ Producto eliminado permanentemente.")
                        break
                    elif confirmar == 'n':
                        print(Fore.YELLOW + "⚠️ Eliminación cancelada voluntariamente.")
                        break
                    else:
                        print(Fore.RED + Style.BRIGHT + "❌ Error: Opción no válida. Ingrese 's' (Sí) o 'n' (No).")
        except sqlite3.Error as e:
            conexion.rollback()
            print(Fore.RED + f"❌ Error crítico al eliminar el registro: {e}. Operación cancelada.")
            registrar_error_log("SQL_DELETE", "eliminar_producto", str(e), {"id_producto_eliminado": id_prod})
        finally:
            conexion.close()

def buscar_por_id():
    """Busca un producto por su clave primaria y despliega su ficha detallada."""
    print("\n" + Fore.CYAN + Style.BRIGHT + "--- Buscar Producto ---")
    while True:
        try:
            id_prod_input = input("Ingrese el ID a consultar: ").strip()
            if not id_prod_input:
                print(Fore.RED + "🆔 Error: El ID es obligatorio.")
                continue
            id_prod = int(id_prod_input)
            break
        except ValueError:
            print(Fore.RED + "🆔 Error: ID inválido. Debe ser un número entero.")

    conexion = crear_conexion()
    if conexion:
        try:
            cursor = conexion.cursor()
            cursor.execute("SELECT * FROM productos WHERE id = ?;", (id_prod,))
            p = cursor.fetchone()
            if p:
                print("\n" + Fore.GREEN + Style.BRIGHT + "--- Ficha de Producto ---")
                print(f"{Fore.BLUE}ID: {Fore.YELLOW}{p[0]}")
                print(f"{Fore.BLUE}Nombre: {Fore.WHITE}{p[1]}")
                print(f"{Fore.BLUE}Descripción: {Fore.WHITE}{p[2] or 'Sin descripción'}")
                print(f"{Fore.BLUE}Stock Disponible: {Fore.WHITE}{p[3]}")
                print(f"{Fore.BLUE}Precio Unitario: {Fore.WHITE}${p[4]:.2f}")
                print(f"{Fore.BLUE}Categoría: {Fore.WHITE}{p[5] or 'Sin categoría'}")
            else:
                print(Fore.RED + "🔍 Error: Producto no localizado.")
        except sqlite3.Error as e:
            print(Fore.RED + f"❌ Error en la consulta de búsqueda: {e}")
            registrar_error_log("SQL_SELECT_ONE", "buscar_por_id", str(e), {"id_buscado": id_prod})
        finally:
            conexion.close()

def reporte_stock_bajo():
    """Genera un reporte de alerta con productos cuya cantidad sea baja y su contador."""
    print("\n" + Fore.CYAN + Style.BRIGHT + "--- Reporte de Stock Bajo ---")
    while True:
        try:
            limite_input = input("Ingrese el límite crítico de stock: ").strip()
            if not limite_input:
                print(Fore.RED + "📉 Error: El límite es obligatorio.")
                continue
            limite = int(limite_input)
            if limite < 0:
                print(Fore.RED + "📉 Error: El límite no puede ser un número negativo.")
                continue
            break
        except ValueError:
            print(Fore.RED + "📉 Error: Ingrese un número entero válido.")

    conexion = crear_conexion()
    if conexion:
        try:
            cursor = conexion.cursor()
            cursor.execute("SELECT * FROM productos WHERE cantidad <= ?;", (limite,))
            productos = cursor.fetchall()
            if not productos:
                print(Fore.GREEN + f"✅ Nivel óptimo: No hay artículos con stock menor o igual a {limite}.")
            else:
                print("\n" + Fore.RED + Style.BRIGHT + f"🚨 ¡ALERTA DE REPOSICIÓN! Stock crítico (<= {limite}):")
                print(Fore.BLUE + f"{'ID':<5} | {'Nombre':<20} | {'Stock':<8} | {'Precio':<10}")
                print(Fore.BLUE + "-" * 50)
                for p in productos:
                    print(f"{Fore.YELLOW}{p[0]:<5} {Fore.WHITE}| {p[1]:<20} | {Fore.RED}{p[3]:<8} {Fore.WHITE}| ${p[4]:<10.2f}")
                
                print(Fore.BLUE + "-" * 50)
                print(Fore.YELLOW + Style.BRIGHT + f"⚠️ Cantidad de productos críticos detectados: {len(productos)}")
        except sqlite3.Error as e:
            print(Fore.RED + f"❌ Error al procesar el reporte: {e}")
            registrar_error_log("SQL_REPORT", "reporte_stock_bajo", str(e), {"limite_ingresado": limite})
        finally:
            conexion.close()
