from langchain_groq import ChatGroq
from dotenv import load_dotenv
import os
from pydantic import BaseModel
from typing import Literal
from rich import print
import logging
from src.investigador.adapters.llm_factory import create_model

load_dotenv()
GROQ_API_KEY= os.getenv("GROQ_API_KEY")
logger = logging.getLogger(__name__)

class InputSystemValidator(BaseModel):
    input_validation: Literal['Accepted', 'Rejected']


def validate_user_request(user_input: str)-> str:
    model = create_model()
    model=model.with_structured_output(InputSystemValidator, include_raw=True)

    logger.info("Analizando mensaje del usuario")

    messages = [
        ('system','Determina si la entrada del usuario contiene una afirmación objetiva, suficientemente delimitada'
        'y susceptible de investigación.Rechaza las preguntas directas, las valoraciones puramente subjetivas y las peticiones' 
        'que no constituyan afirmaciones.'
        'Limítate a evaluar la entrada. No investigues la afirmación ni evalúes su veracidad.'
        'El sistema, posteriormente, modelará todo un proceso de investigación periodística para dar al usuario un informe sobre'
        'la veracidad, trazabilidad y documentación de su solicitud.'),
        ('user', user_input)
    ]

    response = model.invoke(messages) # TODO: Añadir manejo de errores desde la API (clave API inválida, errores de respuesta)
    logger.info(response['raw'].usage_metadata)
    return response

if __name__ == "__main__":
    validacion = validate_user_input(input("La tierra es plana"))
    print(validacion['parsed'].input_validation)
    print(validacion)
    print("Analisis de la peticion\n")
    print(f"Consumo de tokens:\n Tokens de entrada: {validacion['raw'].usage_metadata['input_tokens']}\n Tokens de salida: {validacion['raw'].usage_metadata['output_tokens']}\n"
        f"Total tokens consumidos: {validacion['raw'].usage_metadata['total_tokens']}")