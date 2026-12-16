from langchain.chat_models import init_chat_model
from langchain.agents import create_agent
from langchain_core.language_models import BaseChatModel
from langchain.agents.middleware import ToolCallLimitMiddleware


LLM_CONFIG = {
    "reasoning_format": "parsed",
    "timeout": None,
    "max_retries": 2,
}

MODEL_CONFIG = {
    "groq-gpt-oss-20b": {
        "model_provider": "groq",
        "model": "openai/gpt-oss-20b",
        "temperature": 0,
        "max_tokens": None,
    },
    "groq-gpt-oss-120b": {
        "model_provider": "groq",
        "model": "openai/gpt-oss-120b",
        "temperature": 0,
        "max_tokens": None,
    }
}

AGENT_CONFIG = {
    "tools": [],
    "system_prompt": "",
    "response_format": None,
    "middleware": None
}

def create_model(model_name: str, **kwargs)-> BaseChatModel:
    if model_name not in MODEL_CONFIG:
        raise ValueError("El modelo solicitado no está soportado")
    
    config = LLM_CONFIG | MODEL_CONFIG[model_name] | kwargs
    return init_chat_model(**config)

def build_agent(model: BaseChatModel,**kwargs):
    """Deprecado por ahora, se crea el bucle agéntico a mano en el grafo. Se mantiene aquí el código para futura revisión"""
    config = AGENT_CONFIG | kwargs
    config["model"] = model
    config["middleware"] = [ToolCallLimitMiddleware(
                            tool_name="get_wikipedia_data", # Hardcodeado para pruebas
                            run_limit=2
                        )]
    return create_agent(**config)