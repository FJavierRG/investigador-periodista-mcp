from dataclasses import dataclass

@dataclass
class MainState:
    claim: str
    corpus_id: int | None
    cartography_id: int | None

@dataclass
class New:
    corpus_id: int 
    url: str | None
    body_id: int | None
    enriched_body_id: int | None

@dataclass
class CorpusState:
    claim: str
    corpus_id: int | None
    location: str | None
    year: int | None
    corpus: list[New] | None
    # Puede que haga falta un corpus_id en el futuro para paralelizar la creación, enriquecimiento y posterior consulta del corpus