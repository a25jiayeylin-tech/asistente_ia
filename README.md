# Asistente de Pólizas con IA (RAG + Tool Calling)

Proyecto desarrollado en Python que implementa un asistente virtual capaz de responder dudas sobre condiciones generales de contratación y prestación de servicios leyendo documentos PDF (RAG), además de consultar el estado de contratos de clientes mediante herramientas conectadas a un agente de IA.

## Qué hace este proyecto

* **Búsqueda en documentos (RAG):** Lee un archivo PDF (`data/condiciones.pdf`), divide su contenido en fragmentos y los indexa en una base de datos vectorial local con **ChromaDB** para responder preguntas basadas exclusivamente en las cláusulas del documento.
* **Consulta de datos (Tool Calling):** Utiliza un agente creado con **LangGraph** y **Gemini** que decide automáticamente cuándo buscar información en el PDF y cuándo ejecutar funciones en Python para consultar los datos de una póliza concreta (por ejemplo, `POL-101`).
* **API REST:** Expone el asistente a través de **FastAPI** con documentación interactiva lista para probar desde el navegador.

## Tecnologías utilizadas

* **Lenguaje:** Python 3.12
* **Modelo de IA y Embeddings:** Google Gemini (`gemini-3.5-flash-lite` y `gemini-embedding-001`)
* **Orquestación y Agentes:** LangChain y LangGraph
* **Base de datos vectorial:** ChromaDB + PyPDF
* **Servidor Web:** FastAPI y Uvicorn

## Estructura del proyecto

```text
asistente_ia/
├── data/
│   └── condiciones.pdf    # Documento de condiciones generales de contratación para el RAG
├── src/
│   ├── rag.py             # Carga del PDF, fragmentación y creación de vectores
│   ├── tools.py           # Herramientas del agente (búsqueda en PDF y consulta de contratos)
│   ├── agent.py           # Configuración del modelo Gemini y el agente LangGraph
│   └── api.py             # Endpoints de FastAPI
├── .env                   # Variables de entorno (API Key de Gemini, no incluida en el repo)
├── .gitignore             # Archivos y carpetas ignorados por Git
├── requirements.txt       # Dependencias del proyecto
└── README.md              # Documentación
```

## Cómo ejecutarlo en local

1. **Clonar el repositorio:**
   ```bash
   git clone <URL_DE_TU_REPOSITORIO>
   cd asistente_ia
   ```

2. **Crear y activar el entorno virtual (Python 3.12):**
   ```bash
   python3.12 -m venv .venv
   source .venv/bin/activate
   ```

3. **Instalar las dependencias:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configurar la clave de API:**
   Crea un archivo `.env` en la raíz del proyecto y añade tu clave gratuita de Google AI Studio:
   ```env
   GEMINI_API_KEY=tu_clave_api_aqui
   ```

5. **Arrancar el servidor:**
   ```bash
   uvicorn src.api:app --reload
   ```

6. **Probar el asistente:**
   Abre la URL que aparece en la terminal (`http://127.0.0.1:8000`) y **añade `/docs` al final** para entrar en la interfaz interactiva (`http://127.0.0`), ya que la ruta raíz no tiene vista web. Una vez dentro, despliega `POST /preguntar`, pulsa **Try it out** y envía una pregunta de prueba en formato 
   JSON

   * **Prueba 1 — Buscar en el PDF (RAG):**
     ```json
     {
       "mensaje": "¿Cuántos días tengo para cancelar sin penalización y qué garantía tienen los equipos?"
     }
     ```

   * **Prueba 2 — Buscar datos de un cliente (Tool Calling):**
     ```json
     {
       "mensaje": "Consulta el estado y el plan del contrato CONT-101"
     }
     ```
