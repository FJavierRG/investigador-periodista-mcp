from dataclasses import dataclass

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
    year: int | None = None
    corpus: list[New] | None = None
    # Puede que haga falta un corpus_id en el futuro para paralelizar la creación, enriquecimiento y posterior consulta del corpus