from dotenv import load_dotenv
import os
from pydantic import BaseModel
from typing import Literal
from rich import print
import logging
from investigador.adapters.llm_factory import create_model
from investigador.prompts.validate_user_request_prompt import system_prompt

load_dotenv()
GROQ_API_KEY= os.getenv("GROQ_API_KEY")
logger = logging.getLogger(__name__)

class InputSystemValidator(BaseModel):
    input_validation: bool


def validate_user_request(user_input: str)-> str:
    model = create_model("groq-gpt-oss-20b")
    model=model.with_structured_output(InputSystemValidator, include_raw=True)

    logger.info("Analizando mensaje del usuario")

    messages = [
        ('system',system_prompt),
        ('user', user_input)
    ]

    response = model.invoke(messages) # TODO: Añadir manejo de errores desde la API (clave API inválida, errores de respuesta)
    logger.info(response['raw'].usage_metadata)
    print(response['parsed'].input_validation) # Es un booleano
    return response['parsed'].input_validation

if __name__ == "__main__":
    validacion = validate_user_request(input("La tierra es plana"))
    print(validacion['parsed'].input_validation)
    print(validacion)
    print("Analisis de la peticion\n")
    print(f"Consumo de tokens:\n Tokens de entrada: {validacion['raw'].usage_metadata['input_tokens']}\n Tokens de salida: {validacion['raw'].usage_metadata['output_tokens']}\n"
        f"Total tokens consumidos: {validacion['raw'].usage_metadata['total_tokens']}")