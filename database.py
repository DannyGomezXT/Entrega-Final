# =============================================================================
# ARCHIVO: database.py
# FUNCIÓN: Maneja la conexión con la base de datos SQLite y guarda los
# errores que ocurren en un archivo de log (errores.json).
# =============================================================================

# --- Importaciones ---
import sqlite3
import json
from datetime import datetime
from colorama import Fore

# --- Funciones ---
def registrar_error_log(tipo_evento, funcion_origen, mensaje, detalles=None):
    """
    Registra de forma genérica anomalías y fallos en errores.json (Estructura de 5 partes).
    
    Acepta un diccionario opcional con datos de contexto para facilitar la auditoría.
    """
    archivo_log = "errores.json"
    
    # Estructura de 5 partes fijas
    nuevo_registro = {
        "fecha_hora": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "tipo": tipo_evento,
        "funcion": funcion_origen,
        "mensaje": mensaje,
        "detalles": detalles if detalles is not None else {}
    }
    
    try:
        with open(archivo_log, "r", encoding="utf-8") as archivo:
            lista_logs = json.load(archivo)
    except (FileNotFoundError, json.JSONDecodeError):
        lista_logs = []
        
    lista_logs.append(nuevo_registro)
    try:
        with open(archivo_log, "w", encoding="utf-8") as archivo:
            json.dump(lista_logs, archivo, indent=4, ensure_ascii=False)
    except IOError as e:
        print(f"\n⚠️ Alerta de Sistema: No se pudo escribir el log ({e})")

def crear_conexion():
    """Establece y retorna la conexión física con el archivo de base de datos SQLite."""
    try:
        return sqlite3.connect("inventario.db")
    except sqlite3.Error as e:
        print(Fore.RED + f"❌ Error de conexión en SQLite: {e}")
        # Guarda el fallo de conexión con el detalle del archivo buscado
        registrar_error_log("SQL_CONEXION_CRITICA", "crear_conexion", str(e), {"archivo_buscado": "inventario.db"})
        return None

def crear_tabla():
    """Crea la tabla productos aplicando las restricciones requeridas."""
    conexion = crear_conexion()
    if conexion:
        try:
            cursor = conexion.cursor()
            cursor.execute("""
            CREATE TABLE IF NOT EXISTS productos (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nombre TEXT NOT NULL,
                descripcion TEXT,
                cantidad INTEGER NOT NULL,
                precio REAL NOT NULL,
                categoria TEXT
            );
            """)
            conexion.commit()
        except sqlite3.Error as e:
            conexion.rollback()
            print(Fore.RED + f"❌ Error al crear la estructura de la tabla: {e}")
            registrar_error_log("SQL_CRITICO", "crear_tabla", str(e))
        finally:
            conexion.close()
