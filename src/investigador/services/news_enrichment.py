"""
El mock completo de la noticia se ha guardado en data/mock_cartography.json.
Continuar con el mock completo
"""
from rich import print
from investigador.adapters.llm_factory import create_model
from investigador.models.claims import Noticia
import json # Desarrollo cargar mockdata

class NewsEnricher():

    def _map_information(self, noticia: dict)-> dict:
        model=create_model()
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
    - No introduzcas información ni inferencias ajenas al texto."""),
            ('user', noticia['contenido'])
        ]

        response = model.invoke(messages) # TODO: Añadir manejo de errores desde la API (clave API inválida, errores de respuesta)
        #logger.info(response['raw'].usage_metadata)
        return response
   
   
    def news_enrichment(self, news: list[dict]):
        mock_data = False
        if not mock_data:
            for new in news:
                extracted_info = self._map_informationmap_information(noticia=new)
                extracted_info = extracted_info['parsed']
                print(extracted_info)
                new[0]['Cartography_analisis'] = extracted_info

        print("Noticia extraída mockeada desde Data/ejemplo_noticias_extract.json")
        print("Se va a utilizar una única noticia, con varias informaciónes, mockeadas") # Ya no, cambiar
        with open("/Users/fjrg/Developer/investigador-mcp/data/ejemplo_noticia_extract.json", mode="rb") as f:
            mocked_extracted_info = json.load(f)
        #print(mocked_extracted_info)
        news[0]['Cartography_analsis'] = mocked_extracted_info
        print(news[0])
        return news