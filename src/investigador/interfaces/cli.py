"""
Interfaces con el usuario para el CLI.
"""

import logging
from investigador.services.pipeline import pipeline
from investigador.graphs.main.graph import main_graph
from investigador.models.states import MainState

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def cli_user_input():
    graph = main_graph()
    user_input = input("¿Qué quiere investigar?: ")
    #pipeline(user_input)
    graph.invoke({"claim": user_input})

if __name__ == "__main__":
    cli_user_input()
