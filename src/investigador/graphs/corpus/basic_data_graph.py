from langgraph.graph import START, END, StateGraph
from langgraph.prebuilt import ToolNode, tools_condition
from investigador.tools.wikipedia import get_basic_data
import logging
from investigador.graphs.corpus.nodes import basic_data_agent
from investigador.models.states import MainState, New, CorpusState, AgentMessages
from investigador.models.wikipedia import BasicData



def basic_data_graph():

    builder = StateGraph(AgentMessages)
    builder.add_node("basic_data_agent", basic_data_agent)
    builder.add_node("tools", ToolNode([get_basic_data, BasicData]))
    builder.add_edge(START, "basic_data_agent")
    builder.add_conditional_edges("basic_data_agent", tools_condition)
    builder.add_edge("tools", "basic_data_agent")

    graph = builder.compile()

    return graph