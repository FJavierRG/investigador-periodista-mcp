from langchain.chat_models import init_chat_model

GENERAL_CONFIG = {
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

def create_model(model_name: str, **kwargs):
    if model_name not in MODEL_CONFIG:
        raise ValueError("El modelo solicitado no está soportado")
    
    config = GENERAL_CONFIG | MODEL_CONFIG[model_name] | kwargs
    return init_chat_model(**config)