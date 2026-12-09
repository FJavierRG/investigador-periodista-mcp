from pydantic import BaseModel, Field
from typing import Literal

class Entidad(BaseModel):
    """Actor mencionado en una afirmación"""

    nombre: str = Field(
        description="Nombre tal y como aparece en el texto, sin añadir información ajena al artículo."
    )

    tipo: Literal[
        "persona",
        "organizacion",
        "cargo",
        "colectivo"
    ] = Field(
        description="Naturaleza de la entidad. Persona = individuo identificado por su nombre. "
        "Organizacion = institución, empresa, partido, medio u otra entidad con nombre propio. "
        "Cargo = persona referida solo por su puesto o función, sin nombre (p. ej. 'el ministro', 'la jueza instructora'). "
        "Colectivo = grupo de personas sin nombre propio (p. ej. 'las víctimas', 'los maquinistas')."
    )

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

    entidades: list[Entidad] = Field(
        description="Personas, organizaciones, cargos o colectivos a los que hace referencia la afirmación."
    )

class Noticia(BaseModel):
    """Conjunto de informaciones"""
    informaciones: list[Informacion] = Field (description="Afirmaciones extraídas del artículo")
