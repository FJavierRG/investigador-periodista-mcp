from investigador.models.states import MainState, New, CorpusState
from langgraph.graph import START, END, StateGraph
from langgraph.prebuilt import ToolNode, tools_condition
from investigador.tools.wikipedia import get_basic_data
import logging
from investigador.graphs.corpus.basic_data_graph import basic_data_graph

def corpus_graph():

    builder = StateGraph(CorpusState)
    builder.add_node("basic_data_graph", basic_data_graph())
    builder.add_edge(START, "basic_data_graph")
  
    """
    builder.add_node("confirmacion humana") # Human in the loop: preguntar si el caso es el identificado Si: se sigue/No: reintentos
    # TODO: Testear hasta aquí. Añadir trazabilidad y guardrails antes de continuar
    builder.add_node("recuperacion de urls")
    builder.add_node("trafilatura")
    builder.add_node("enriquecimiento")
    """
    graph = builder.compile()

    return graph

if __name__ == "__main__":
    claim = "El ataque a las torres gemelas fue del gobierno"
    state = MainState(claim=claim)
    graph = corpus_graph()
    response = graph.invoke(state)
    print(response)
