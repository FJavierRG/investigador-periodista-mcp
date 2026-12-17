from langgraph.graph import START, END, StateGraph
from langgraph.prebuilt import ToolNode, tools_condition
from investigador.tools.wikipedia import get_basic_data
import logging
from investigador.graphs.corpus.nodes import basic_data_agent
from investigador.models.states import MainState, New, CorpusState, AgentMessages
from rich import print
from langchain_core.messages import AIMessage

def custom_tools_condition(state: AgentMessages):
    ai_message = state.messages[-1]
    if isinstance(ai_message, AIMessage):
        if ai_message.tool_calls:
            tool_name = ai_message.tool_calls[0]['name']
            print(tool_name)
            return tool_name

def process_result(state: AgentMessages):
    ai_message = state.messages[-1]
    return {"location": ai_message.tool_calls[0]['args']['location'], 
            "start_year":ai_message.tool_calls[0]['args']['start_year'],
            "end_year": ai_message.tool_calls[0]['args']['end_year'] }

def basic_data_graph():
    builder = StateGraph(AgentMessages)
    builder.add_node("basic_data_agent", basic_data_agent)
    builder.add_node("tools", ToolNode([get_basic_data]))
    builder.add_node("custom_tools_condition", custom_tools_condition)
    builder.add_node("process_result", process_result)
    builder.add_edge(START, "basic_data_agent")
    builder.add_conditional_edges("basic_data_agent", custom_tools_condition, {
        "get_basic_data": "tools",
        "BasicData": "process_result"
    })
    #builder.add_conditional_edges("basic_data_agent", tools_condition)
    
    builder.add_edge("tools", "basic_data_agent")

    graph = builder.compile()

    return graph