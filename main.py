from functions.functions import hola_mundo
from fastapi import FastAPI
from models.tablas import insert_datos
from models.tablas import select

app = FastAPI()

@app.get("/")
async def inicio():
    resultado = hola_mundo("Benjamin", 21)
    return resultado

@app.get("/insert/{nombre}/{edad}")
async def insertar(nombre:str, edad:int):
    try:
        insert_datos(nombre,edad)
        return "Datos insertados correctamente"
    except:
        return "No funciono, intenta de nuevo"

    finally:
        return "Error no encontrado"
    
@app.get("/seleccionar")
async def seleccionar():
    resultado = select()
    return resultado