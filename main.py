from fastapi import FastAPI
from pydantic import BaseModel
from pymongo import MongoClient
from dotenv import load_dotenv
import os

# ✅ 1. Cargar variables del archivo .env
load_dotenv()

# ✅ 2. Conexión a MongoDB
client = MongoClient(os.getenv("MONGO_URI"))
db = client["ClusterCaja"]      # Nombre de tu Base de Datos en Atlas

consultas_col = db["Consultas"]
laboratorio_col = db["Laboratorios"]
imagenes_col = db["USG_RayosX"]

# ✅ 3. Iniciar API
app = FastAPI(title="API Centro Médico")

# ✅ 4. MODELOS
class Consulta(BaseModel):
    Fecha: str
    Turno: str
    Nombre: str
    Apellido: str
    Telefono: str
    Edad: str
    Talla: str
    Genero: str
    Procedimiento: str
    Descripcion: str
    Doctor: str
    Especialidad: str
    Aseguradora: str
    Monto: float
    Descuento: float
    TotalPagar: float

class Laboratorio(BaseModel):
    Fecha: str
    Nombre: str
    Apellido: str
    Edad: str
    Genero: str
    Aseguradora: str
    Doctor: str
    Especialidad: str
    Examenes: list
    Subtotal: float
    Descuento: float
    TotalPagar: float

class Imagenes(BaseModel):
    Fecha: str
    Paciente: str
    Apellido: str
    Genero: str
    Edad: str
    Aseguradora: str
    Doctor: str
    Especialidad: str
    Examenes: list
    TotalPagar: float

# ✅ 5. ENDPOINTS

@app.post("/api/consultas")
def guardar_consulta(data: Consulta):
    consultas_col.insert_one(data.dict())
    return {"mensaje": "✅ Consulta guardada en MongoDB"}

@app.post("/api/laboratorios")
def guardar_laboratorio(data: Laboratorio):
    laboratorio_col.insert_one(data.dict())
    return {"mensaje": "✅ Laboratorio guardado en MongoDB"}

@app.post("/api/imagenes")
def guardar_imagenes(data: Imagenes):
    imagenes_col.insert_one(data.dict())
    return {"mensaje": "✅ Registro USG/Rayos X guardado en MongoDB"}
