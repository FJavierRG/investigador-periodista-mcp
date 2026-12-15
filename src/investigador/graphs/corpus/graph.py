from investigador.models.states import MainState, New, CorpusState
from langgraph.graph import START, END, StateGraph
import logging

def corpus_graph():
    """
    Placeholder orientativo.
    'hereda' el claim del state del Main
    """
    builder = StateGraph(CorpusState)
    builder.add_node("basic_data_agent")
    builder.add_node("confirmacion humana")
    builder.add_node("recuperacion de urls")
    builder.add_node("trafilatura")
    builder.add_node("enriquecimiento")
    graph = builder.compile()

    return graph