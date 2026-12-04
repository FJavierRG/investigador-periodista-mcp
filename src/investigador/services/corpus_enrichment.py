"""
El mock completo de la noticia se ha guardado en data/mock_cartography.json.
Continuar con el mock completo
"""
from rich import print
from investigador.adapters.llm_factory import create_model
from investigador.models.claims import Noticia

class NewsEnricher():

    def _map_information(self, noticia: dict)-> dict:
        model=create_model(max_tokens=8192)
        model=model.with_structured_output(Noticia, method="json_schema", include_raw=True)
        # TODO: Separar prompts en otro archivo
        messages = [
            ('system',"""Extrae las afirmaciones informativamente relevantes del artículo periodístico conforme al esquema de salida proporcionado.

        El objetivo es registrar qué se dice, quién lo dice y con qué grado de certeza, sin evaluar la veracidad de las afirmaciones ni la credibilidad de las fuentes.

        - Cada afirmación debe ser atómica, concisa y comprensible fuera del contexto del artículo.
        - Conserva el significado original, incluidas las negaciones, condiciones y matices de incertidumbre.
        - Distingue las afirmaciones del medio de aquellas atribuidas a fuentes externas. Reproducir una afirmación no implica respaldarla.
        - Determina la certeza según el compromiso expresado por la fuente, no según tus conocimientos externos.
        - Incluye tanto afirmaciones factuales como opiniones, valoraciones, hipótesis y predicciones.
        - Elimina duplicidades semánticas de una misma fuente, pero conserva las afirmaciones coincidentes de fuentes distintas.
        - No introduzcas información ni inferencias ajenas al texto.
        - Si el artículo no contiene afirmaciones, devuelve una lista vacía."""),
            ('user', noticia['contenido'])
        ]

        response = model.invoke(messages) # TODO: Añadir manejo de errores desde la API (clave API inválida, errores de respuesta)
        return response
   
   
    def corpus_enrichment(self, news: list[dict]):
        for new in news:
            extracted_info = self._map_information(noticia=new)
            extracted_info = extracted_info['parsed']
            new['Cartography_analysis'] = extracted_info


        return news