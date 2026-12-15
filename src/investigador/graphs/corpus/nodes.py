from investigador.models.states import MainState, New, CorpusState
from investigador.tools.wikipedia import get_wikipedia_data
from investigador.adapters.llm_factory import create_model, build_agent
from investigador.prompts.basic_data_prompt import agent_prompt

def basic_data_agent(state: CorpusState):
    prompt = agent_prompt
    tools = [get_wikipedia_data]
    model = create_model("groq-gpt-oss-120b")
    agent = build_agent(model = model, 
                        system_prompt = prompt,
                        tools = tools
                        #Hardcodeado en Factory el ToolCallLimitMiddleware para pruebas a la Tool de Wikipedia
                        )

    user_claim = state.claim

    response = agent.invoke(
        {"messages": [
            {"role": "user", "content": user_claim}
            ]
        }
        )
        

    return response

if __name__ == "__main__":
    state = CorpusState(
        claim="El accidente de Urda fue culpa del gobierno"
    )
    response = basic_data_agent(state)
    for message in response["messages"]:
        message.pretty_print()