from langchain_groq import init_chat_model

CONFIG = {
    "model": "openai/gpt-oss-20b",
    "temperature": 0,
    "max_tokens": None,
    "reasoning_format": "parsed",
    "timeout": None,
    "max_retries": 2,
}

def create_model(**kwargs):
    config = CONFIG | kwargs
    return init_chat_model(**config)