from dataclasses import dataclass, field
from typing import Annotated
from langgraph.graph.message import add_messages

@dataclass
class MainState:
    claim: str
    corpus_id: int | None = None
    cartography_id: int | None = None

@dataclass
class New:
    corpus_id: int 
    url: str | None = None
    body_id: int | None = None
    enriched_body_id: int | None = None

@dataclass
class CorpusState:
    claim: str
    corpus_id: int | None = None
    location: str | None = None
    start_year: int | None = None
    end_year: int | None = None
    corpus: list[New] | None = None

@dataclass
class AgentMessages(CorpusState):
    messages: Annotated[list, add_messages] = field(default_factory=list)