"""
Interfaces con el usuario para el CLI.
"""

import logging
from investigador.services.pipeline import pipeline
from investigador.graphs.main.graph import main_graph
from investigador.models.states import MainState
from investigador.exceptions import LLMProviderUnavailableError

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def cli_user_input():
    graph = main_graph()
    user_input = input("¿Qué quiere investigar?: ")
    try:
        graph.invoke({"claim": user_input})
    except LLMProviderUnavailableError as e:
        print("No se ha podido completar la investigación. El proveedor de LLM no está disponible. Vuelve a intentarlo más tarde.")
    except Exception as e:
        print("No se ha podido completar la investigación.")

if __name__ == "__main__":
    cli_user_input()
