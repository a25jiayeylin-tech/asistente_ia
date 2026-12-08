from langchain_core.tools import tool
from src.rag import retriever

@tool
def buscar_condiciones_servicio(consulta: str) -> str:
    """Busca horarios de soporte, plazos de entrega, facturación, cancelación, garantías y protección de datos dentro del PDF de condiciones generales"""
    docs = retriever.invoke(consulta)
    return "\n\n".join([doc.page_content for doc in docs])

@tool
def consultar_datos_contrato(numero_contrato: str) -> str:
    """Consulta el titular, plan contratado (Básico o Avanzado), estado y facturación de un contrato a partir de su código"""
    base_datos_simulada = {
        "CONT-101": "Titular: Ana García | Plan: Avanzado (Soporte 24/365 prioritario) | Estado: Activo | Pago al día",
        "CONT-202": "Titular: Carlos Ruiz | Plan: Básico (Soporte L-V 08:30-19:00) | Estado: Pendiente de renovación"
    }
    return base_datos_simulada.get(numero_contrato.upper(), "No se encontró ninguna póliza con ese número.")

herramientas = [buscar_condiciones_servicio, consultar_datos_contrato]
