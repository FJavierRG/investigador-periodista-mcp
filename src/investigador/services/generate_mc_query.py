from dotenv import load_dotenv
import os
from pydantic import BaseModel
from rich import print
import logging
from investigador.adapters.llm_factory import create_model
from investigador.prompts.generate_mc_query_prompt import system_prompt

load_dotenv()
GROQ_API_KEY= os.getenv("GROQ_API_KEY")
logger = logging.getLogger(__name__)

class QueryGenerator(BaseModel):
    querys: list[str]


def generate_mc_query(user_input: str)-> list[str]:
    # TODO: Los parámetros y la sintaxis de media cloud deberían ser explícitos y descriptivos para no tener que usar un LLM como este de creación de queries y se use una Tool en su lugar
    model=create_model()
    model=model.with_structured_output(QueryGenerator, include_raw=True)

    #logger.info(f"Query generator: Mensaje del usuario {user_input}")

    messages = [
        ('system', system_prompt),
        ('user', user_input)
    ]

    response = model.invoke(messages) # TODO: Añadir manejo de errores desde la API (clave API inválida, errores de respuesta)
    logger.info(response['raw'].usage_metadata)
    return response

if __name__ == "__main__":
    query = generate_mc_query("El accidente de Urda fue culpa de un error humano")
    print(query['raw'].usage_metadata)
    print(query['parsed'].querys)
