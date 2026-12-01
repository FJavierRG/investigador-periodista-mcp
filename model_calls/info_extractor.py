"""
Debido a la pobre capacidad del modelo gratuito gpt-oss-20b es imposible extraer el contenido tal y como se busca.
Pruebas con otros modelos en interfaz de ChatGPT, sin embargo, muestran que el prompt y esquema actual son efectivos.
Se ha tomado una copia de la respuesta de ChatGPT modelo 6.2 reasoning Medium y guardado en 'ejemplo_noticia_extract.json"
"""

from langchain_groq import ChatGroq
from dotenv import load_dotenv
import os
from rich import print
import logging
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

load_dotenv()
GROQ_API_KEY= os.getenv("GROQ_API_KEY")
logger = logging.getLogger(__name__)


def map_information(noticia: str)-> str:
    model=ChatGroq(
        model="openai/gpt-oss-20b",
        temperature=0,
        max_tokens=None,
        reasoning_effort="low",  # con el esfuerzo por defecto (medium) Groq devolvía json_validate_failed con failed_generation vacío
        reasoning_format="parsed",
        timeout=None,
        max_retries=2,
    )
    model=model.with_structured_output(Extraccion, method="json_schema", include_raw=True)

    messages = [
        ('system',"""Extrae las afirmaciones informativamente relevantes del artículo periodístico conforme al esquema de salida proporcionado.

El objetivo es registrar qué se dice, quién lo dice y con qué grado de certeza, sin evaluar la veracidad de las afirmaciones ni la credibilidad de las fuentes.

- Cada afirmación debe ser atómica, concisa y comprensible fuera del contexto del artículo.
- Conserva el significado original, incluidas las negaciones, condiciones y matices de incertidumbre.
- Distingue las afirmaciones del medio de aquellas atribuidas a fuentes externas. Reproducir una afirmación no implica respaldarla.
- Determina la certeza según el compromiso expresado por la fuente, no según tus conocimientos externos.
- Incluye tanto afirmaciones factuales como opiniones, valoraciones, hipótesis y predicciones.
- Elimina duplicidades semánticas de una misma fuente, pero conserva las afirmaciones coincidentes de fuentes distintas.
- No introduzcas información ni inferencias ajenas al texto."""),
        ('user', noticia)
    ]

    response = model.invoke(messages) # TODO: Añadir manejo de errores desde la API (clave API inválida, errores de respuesta)
    #logger.info(response['raw'].usage_metadata)
    return response

if __name__ == "__main__":
    ejemplo = """
    NACIONALNOTICIA28 nov 2026 - 08:01
20MINUTOS |
Añádenos en Google

La caída del sistema de seguridad LZB y la orden de reanudar la marcha desde el centro de control de Adif centran la investigación. La jueza ha prorrogado el secreto de sumario hasta el 28 de diciembre.

La Alta Velocidad Madrid-Andalucía sigue suspendida un mes después de Urda y Ouigo aleja que reabra en el puente de diciembre
Este sábado se cumple un mes del accidente ferroviario de Urda (Toledo), en el que murieron 69 personas y más de 150 resultaron heridas tras la colisión por alcance de un tren AVE de Renfe con otro de Iryo en la línea de alta velocidad Madrid-Sevilla. El accidente provocó la dimisión del ministro de Transportes, Óscar Puente, y del presidente de Adif, Luis Pedro Marco de la Peña.

Un mes después, tanto la investigación técnica como la judicial siguen abiertas. Las explicaciones ofrecidas hasta ahora por Transportes sitúan el foco en el fallo del sistema de seguridad de la línea y en las decisiones adoptadas posteriormente desde el centro de control de Adif en Atocha.

Qué se sabe sobre las causas del accidente

El entonces ministro de Transportes, Óscar Puente, explicó en los días posteriores al accidente que se había producido un problema de comunicación entre los equipos informáticos de la estación de Urda que provocó la caída del sistema de seguridad LZB en un tramo de 63 kilómetros de la línea de alta velocidad Madrid-Sevilla.


Este sistema permite supervisar la circulación de los trenes y actuar automáticamente sobre su velocidad. Tras la avería, la circulación pasó a gestionarse mediante un sistema de seguridad alternativo. Puente cifró en 170 las incidencias de este tipo registradas durante 2026 y aseguró que se trataba de una cifra en línea con la media europea.

En su comparecencia ante la Diputación Permanente del Congreso, el pasado 3 de noviembre, el entonces ministro volvió a apuntar a un problema de comunicación entre tres ordenadores. Se desconoce todavía qué provocó este fallo.

Aurora boreal vista desde la cabina de un avión
"Que un sistema falle no sé cuántas veces al año no existe": el tren puede 'copiar' al avión más control o mejores carreras, no tecnología
El otro punto en el que se centra la investigación es la orden que recibió el maquinista del AVE de Renfe desde el centro de control de Adif en Atocha para reanudar la marcha con normalidad cuando el tren de Iryo permanecía detenido más adelante. Puente calificó de "inexplicable" esta decisión y señaló la necesidad de analizar los procedimientos de seguridad, la formación de los trabajadores del centro de control y los mecanismos de supervisión de sus decisiones.

Por otro lado, el Ministerio de Transportes aclaró el pasado 1 de noviembre que algunas de las incidencias recogidas en una primera ficha del accidente, como la falta de tensión eléctrica y la ocupación de una segunda vía, fueron consecuencia de la colisión y no se produjeron antes de ella. El departamento aseguró también que las comunicaciones entre los maquinistas y el centro de control se habían desarrollado sin problemas.



En cuanto al estado de los trenes, fuentes de Iryo confirmaron a Efe el pasado 5 de noviembre que el convoy accidentado había superado una revisión integral dos días antes del siniestro, en la que también se habían comprobado sus sistemas de señalización.

Un mes después del accidente, sigue sin esclarecerse el origen de la avería del LZB, las circunstancias en las que se autorizó al AVE de Renfe a reanudar la marcha y si los protocolos de seguridad se aplicaron correctamente. """
    extraccion = map_information(noticia=ejemplo)
    print(extraccion)
