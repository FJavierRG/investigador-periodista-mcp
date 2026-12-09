"""
El mock completo de la noticia se ha guardado en data/mock_cartography.json.
Continuar con el mock completo
"""
from rich import print
from investigador.adapters.llm_factory import create_model
from investigador.models.claims import Noticia
from investigador.prompts.corpus_enrichment_prompt import system_prompt

class NewsEnricher():

    def _map_information(self, noticia: dict)-> dict:
        model=create_model(max_tokens=8192)
        model=model.with_structured_output(Noticia, method="json_schema", include_raw=True)
        # TODO: Separar prompts en otro archivo
        messages = [
            ('system',system_prompt),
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