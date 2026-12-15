from investigador.models.states import MainState, New, CorpusState
from investigador.services.validate_user_request import validate_user_request
from investigador.tools.wikipedia import get_wikipedia_data
from langgraph.types import Command
from langgraph.graph import START, END, StateGraph
import logging

logger = logging.getLogger(name="__main__")

# Nodo
def validate_input(state: MainState):
    is_valid = validate_user_request(state.claim)
    if is_valid:
        return Command(
            goto="generate_corpus"
        )
    else:
        return Command(
            goto=END
        )


# TODO: Hay que reorganizar caroeta graphs. Dividir por grafo: main, corpus, cartógrafo (por ahora) y dentro tener graph.py y nodes.py

def corpus_graph():
    """
    Placeholder orientativo.
    'hereda' el claim del state del Main
    """
    builder = StateGraph(CorpusState)
    builder.add_node("localizacion")
    builder.add_node("confirmacion humana")
    builder.add_node("recuperacion de urls")
    builder.add_node("trafilatura")
    builder.add_node("enriquecimiento")

def graph_builder():
    builder = StateGraph(MainState)
    builder.add_node("validate_input", validate_input)
    builder.add_node("generate_corpus", corpus_graph)
    builder.add_edge(START, "validate_input")
    graph = builder.compile()
    logger.info("Builder completado")

    return graph