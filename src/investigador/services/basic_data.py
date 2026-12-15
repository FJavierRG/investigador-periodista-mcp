# SE ESTÁ MOVIENDO A TOOL

from investigador.adapters.llm_factory import create_model
from investigador.prompts.basic_data_prompt import system_prompt
from rich import print
from pydantic import BaseModel, Field
from investigador.adapters.wikipedia_client import get_wikipedia_data
import logging

class BasicData(BaseModel): 
    location: str = Field(description="Localización geográfica del hecho principal. Servirá para dirigir la investigación y acotar búsquedas futuras")
    start_year: int = Field (description="Año en la que se sitúa el hecho o empieza el hecho si abarca más de un año")
    end_year: int | None = Field(default= None, description="Año en el que termina el hecho solo si aexiste un rango relevante") 

def get_basic_data(wikipedia_query: str):
    """
    Devuelve información geográfica y temporal sobre un acontecimiento específico.
    La búsqueda no es literal, busca por palabras claves separadas por espacio.
    Sensible a temas que se solapan.
    Actualmente devuelve una única entrada, valorar si deberían ser varias y dejar al agente ppl organizar
    """
    # TODO: Desacoplar de wikipedia y añadir alternativas por si wikipedia no diera resultado.
    wiki_data = get_wikipedia_data(wikipedia_query)
    model = create_model("groq-gpt-oss-20b")
    model = model.with_structured_output(BasicData, include_raw=True)

    messages = [
        ('system', system_prompt),
        ('user', wiki_data)
    ]

    response = model.invoke(messages)
    print(response)

if __name__ == "__main__":
    logging.basicConfig(level=logging.WARNING)

    logging.getLogger("investigador").setLevel(logging.INFO)
    get_basic_data("Asesinato Marta del Castillo")