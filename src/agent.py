from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langgraph.prebuilt import create_react_agent
from src.tools import herramientas

load_dotenv()

llm = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite", temperature=0)

agente_servicios = create_react_agent(
    llm,
    tools=herramientas,
    prompt="Eres un asistente virtual especializado en atención al cliente, contratos y condiciones de prestación de servicios tecnológicos. Usa tus herramientas para consultar el documento oficial o los datos del cliente y responde siempre con precisión y claridad"
)
