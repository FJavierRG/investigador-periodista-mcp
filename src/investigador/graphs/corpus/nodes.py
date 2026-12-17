from investigador.models.states import MainState, New, CorpusState, AgentMessages
from investigador.tools.wikipedia import get_basic_data
from investigador.adapters.llm_factory import create_model
from investigador.prompts.basic_data_prompt import agent_prompt
from investigador.models.wikipedia import BasicData
from rich import print



def basic_data_agent(state: AgentMessages):
    prompt = agent_prompt
    tools = [get_basic_data, BasicData]
    model = create_model("groq-gpt-oss-20b")
    model = model.bind_tools(tools)
    """SEGUIR DESDE AQUÍ, INVESTIGAR POR QUÉ RESPONDE PIDIENDO UNA FRASE"""
    user_claim = state.claim # Viene de CorpusState
    history = state.messages # Viene de AgentMessages

    print(f"LISTADO DE MENSAJES EN ESTADO: {state.messages}")

    first_message = False
    if not history:
        history = [{"role": "user", "content": user_claim}]
        first_message = True
    response = model.invoke([
            {"role": "system", "content": prompt},
            *history
            ]
        )
    response.pretty_print()
    if first_message:
        return {"messages": history + [response]} # response es un objeto AIMessage, al unirlo a la lista history sin [] peta
    return {"messages": response}

if __name__ == "__main__":
    state = CorpusState(
        claim="Ejemplo"
    )
    response = basic_data_agent(state)
    response.pretty_print()