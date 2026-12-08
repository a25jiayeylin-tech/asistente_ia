from fastapi import FastAPI
from pydantic import BaseModel
from src.agent import agente_servicios

app = FastAPI(title="Asistente de Contratos y Servicios con IA")

class Pregunta(BaseModel):
    mensaje: str

@app.post("/preguntar")
def preguntar_al_asistente(pregunta: Pregunta):
    respuesta = agente_servicios.invoke({"messages": [("user", pregunta.mensaje)]})
    texto_final = respuesta["messages"][-1].content
    return {"respuesta": texto_final}
