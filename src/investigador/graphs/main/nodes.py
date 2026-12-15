from investigador.models.states import MainState, New, CorpusState
from investigador.services.validate_user_request import validate_user_request
from langgraph.types import Command
from langgraph.graph import START, END, StateGraph
import logging

logger = logging.getLogger(name="__main__")# Nodo


def validate_input(state: MainState):
    is_valid = validate_user_request(state.claim)
    if is_valid:
        return Command(
            goto="generate_corpus"
        )
    else:
        return Command(
            goto=END
        )
