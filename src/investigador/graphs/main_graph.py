from investigador.models.states import MainState, New, CorpusState
from investigador.services.validate_user_request import validate_user_request
from langgraph.types import Command
from langgraph.graph import START, END, StateGraph
import logging

logger = logging.getLogger(name="__main__")

def validate_input(state: MainState):
    is_valid = validate_user_request(state.claim)
    if is_valid:
        return Command(
            goto="prueba_generar_corpus"
        )
    else:
        return Command(
            goto=END
        )
def prueba_generar_corpus(state: MainState):
    print("Prueba validar corpus")

def graph_builder():
    builder = StateGraph(MainState)
    builder.add_node("validate_input", validate_input)
    builder.add_node("prueba_generar_corpus", prueba_generar_corpus)
    builder.add_edge(START, "validate_input")
    graph = builder.compile()
    logger.info("Builder completado")

    return graph