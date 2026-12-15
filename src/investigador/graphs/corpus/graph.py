from investigador.models.states import MainState, New, CorpusState
from langgraph.graph import START, END, StateGraph
import logging
from investigador.graphs.corpus.nodes import basic_data_agent

def corpus_graph():
    """
    Placeholder orientativo.
    'hereda' el claim del state del Main
    """
    builder = StateGraph(CorpusState)
    builder.add_node("basic_data_agent", basic_data_agent)
    builder.add_node("confirmacion humana") # Human in the loop: preguntar si el caso es el identificado Si: se sigue/No: reintentos
    
    # TODO: Testear hasta aquí. Añadir trazabilidad y guardrails antes de continuar
    builder.add_node("recuperacion de urls")
    builder.add_node("trafilatura")
    builder.add_node("enriquecimiento")
    graph = builder.compile()

    return graph