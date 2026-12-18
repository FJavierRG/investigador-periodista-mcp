
from investigador.graphs.corpus.nodes import basic_data_agent
from investigador.exceptions import LLMProviderUnavailableError
from unittest.mock import patch
from investigador.models.states import AgentMessages
from groq import APIConnectionError
import pytest
import httpx


def test_basic_data_agent():
    state = AgentMessages(claim="Ejemplo")

    error = APIConnectionError(
    request=httpx.Request("POST", "https://api.groq.com")
)
    with patch("langchain_groq.ChatGroq.invoke", side_effect=error):
        with pytest.raises(LLMProviderUnavailableError):
            basic_data_agent(state)