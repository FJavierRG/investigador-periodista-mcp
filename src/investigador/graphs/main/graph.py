from investigador.models.states import MainState, New, CorpusState
from investigador.graphs.corpus.main_graph import corpus_graph
from investigador.graphs.main.nodes import validate_input
from langgraph.graph import START, END, StateGraph
import logging

logger = logging.getLogger(name="__main__")


def main_graph():
    builder = StateGraph(MainState)
    builder.add_node("validate_input", validate_input)
    builder.add_node("generate_corpus", corpus_graph())
    builder.add_edge(START, "validate_input")
    graph = builder.compile()
    logger.info("Builder completado")

    return graph