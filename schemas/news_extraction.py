from pydantic import BaseModel, Field
from typing import Literal

class Informacion(BaseModel):
    """Afirmación extraída de una noticia"""

    afirmacion: str = Field(
        description="Proposición atómica, concisa y comprensible por sí misma."
    )

    fuente: str = Field(
        description="Persona, organización o medio que sostiene la emisión final de la afirmación."
    )

    tipo_atribucion: Literal[
        "propia",
        "externa_identificada",
        "externa_no_identificada"
    ] = Field(
        description="Relación entre el medio y la fuente de la afirmación. Propia = el medio. Externa identificada = alguien ajeno al medio." \
        "Externa no identificada = alguien ajeno al medio, sin identificar"
    )

    certeza: Literal[
        "cierta",
        "probable",
        "posible",
        "indeterminada"
    ] = Field(
        description="Grado de compromiso epistémico expresado por la fuente, independientemente de la veracidad de la afirmación."
    )

    entidades: list[str] = Field(
        description="Personas, organizaciones o colectivos a los que hace referencia la afirmación."
    )

class Extraccion(BaseModel):
    """Conjunto de informaciones de una noticia"""
    informaciones: list[Informacion] = Field (description="Afirmaciones extraídas del artículo")
