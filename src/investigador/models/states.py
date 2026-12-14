from dataclasses import dataclass

@dataclass
class MainState:
    claim: str
    corpus_id: int | None
    cartography_id: int | None

@dataclass
class New:
    url: str
    body_id: int
    enriched_body_id: int

@dataclass
class CorpusState:
    location: str
    year: int
    mc_query: str # Si se mete MC como tool este campo sobrará, lo haría el agente en tiempo de ejecución
    corpus: list[New]
    # Puede que haga falta un corpus_id en el futuro para paralelizar la creación, enriquecimiento y posterior consulta del corpus