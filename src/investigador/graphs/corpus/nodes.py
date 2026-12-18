from investigador.models.states import MainState, New, CorpusState, AgentMessages
from investigador.tools.wikipedia import get_basic_data
from investigador.adapters.llm_factory import create_model
from investigador.prompts.basic_data_prompt import agent_prompt
from investigador.models.wikipedia import BasicData
from rich import print
import logging
from investigador.exceptions import LLMProviderUnavailableError
from groq import (
    APIConnectionError,
    APITimeoutError,
    InternalServerError,
    RateLimitError
)

logger = logging.getLogger(name=__name__)

def basic_data_agent(state: AgentMessages):
    prompt = agent_prompt
    tools = [get_basic_data, BasicData]
    model = create_model("groq-gpt-oss-20b")
    model = model.bind_tools(tools)
    user_claim = state.claim # Viene de CorpusState
    history = state.messages # Viene de AgentMessages

    #print(f"LISTADO DE MENSAJES EN ESTADO: {state.messages}")

    first_message = False
    if not history:
        history = [{"role": "user", "content": user_claim}]
        first_message = True
    try:
        response = model.invoke([ # Invoke ya incorpora reintentos
                {"role": "system", "content": prompt},
                *history
                ]
            )
    except (APIConnectionError,
        APITimeoutError,
        InternalServerError,
        RateLimitError) as e:
        logger.exception("Error con el proveedor al invocar al modelo")
        raise LLMProviderUnavailableError() from e
    except Exception:
        logger.exception("Error al invocar al modelo")
        raise
    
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