from .connect import conn

def crear_tabla():
    conexion = conn()
    cursor = conexion.cursor()

    sql = """CREATE TABLE IF NOT EXISTS usuarios (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nombre TEXT,
        edad INTEGER)"""
    
    cursor.execute(sql)
    cursor.close()

def insert_datos(nombre:str, edad:int):
    conexion = conn()
    cursor = conexion.cursor()

    sql = "INSERT INTO usuarios (nombre, edad) VALUES (?, ?)"
    datos = (nombre, edad)

    cursor.execute(sql, datos)
    conexion.commit()
    cursor.close()

def select():
    conexion = conn()
    cursor = conexion.cursor()

    sql = "SELECT * FROM usuarios"

    resultado = cursor.execute(sql).fetchall()
    cursor.close()
    return resultado